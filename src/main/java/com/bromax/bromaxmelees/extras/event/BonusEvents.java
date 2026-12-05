package com.bromax.bromaxmelees.extras.event;

import com.bromax.bromaxmelees.extras.item.ExtrasWeapon;
import com.bromax.bromaxmelees.extras.tier.ModdedTier;
import net.minecraft.world.damagesource.DamageSource;
import net.minecraft.world.damagesource.DamageTypes;
import net.minecraft.world.entity.EquipmentSlot;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.ai.attributes.Attribute;
import net.minecraft.world.entity.ai.attributes.AttributeModifier;
import net.minecraft.world.item.ItemStack;
import net.minecraftforge.event.ItemAttributeModifierEvent;
import net.minecraftforge.event.TickEvent;
import net.minecraftforge.event.entity.living.LivingDamageEvent;
import net.minecraftforge.event.entity.living.LivingHurtEvent;
import net.minecraftforge.event.entity.living.LootingLevelEvent;

import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.List;
import java.util.UUID;

/**
 * Applies material bonuses from damage events rather than Item.hurtEnemy, so they fire for
 * vanilla attacks and for BHB's direct target.hurt() attacks (including its AOE sweeps) alike.
 */
public final class BonusEvents {

    private record Hit(ItemStack weapon, LivingEntity target, LivingEntity attacker, float dealt) {}

    /** Landed hits waiting for the end of the tick: on-hit effects run after the damage is in. */
    private static final List<Hit> LANDED = new ArrayList<>();

    /** The attacker's main-hand ExtrasWeapon if this is a direct melee hit, else empty stack. */
    private static ItemStack meleeWeapon(DamageSource source) {
        if (!(source.getEntity() instanceof LivingEntity attacker)) return ItemStack.EMPTY;
        if (source.getDirectEntity() != attacker) return ItemStack.EMPTY;
        if (!source.is(DamageTypes.PLAYER_ATTACK) && !source.is(DamageTypes.MOB_ATTACK)) return ItemStack.EMPTY;
        ItemStack weapon = attacker.getMainHandItem();
        if (!(weapon.getItem() instanceof ExtrasWeapon ew) || ew.isPersistBroken(weapon)) return ItemStack.EMPTY;
        return weapon;
    }

    public static void onHurt(LivingHurtEvent event) {
        if (event.getEntity().level().isClientSide()) return;
        ItemStack weapon = meleeWeapon(event.getSource());
        if (weapon.isEmpty()) return;
        LivingEntity attacker = (LivingEntity) event.getSource().getEntity();
        ModdedTier tier = ((ExtrasWeapon) weapon.getItem()).tier();
        event.setAmount(tier.modifyDamage(event.getEntity(), attacker, event.getAmount()));
    }

    public static void onDamage(LivingDamageEvent event) {
        if (event.getEntity().level().isClientSide()) return;
        ItemStack weapon = meleeWeapon(event.getSource());
        if (weapon.isEmpty()) return;
        // the stack as swung: BHB's off-hand attacks swap the hands back before the tick ends
        LANDED.add(new Hit(weapon, event.getEntity(), (LivingEntity) event.getSource().getEntity(), event.getAmount()));
    }

    public static void onServerTick(TickEvent.ServerTickEvent event) {
        if (event.phase != TickEvent.Phase.END || LANDED.isEmpty()) return;
        // effects may deal damage of their own, which queues for the next tick
        List<Hit> hits = new ArrayList<>(LANDED);
        LANDED.clear();
        for (Hit h : hits) {
            if (h.weapon().getItem() instanceof ExtrasWeapon ew) ew.onMeleeHit(h.weapon(), h.target(), h.attacker(), h.dealt());
        }
    }

    // Adds Looting bonus to weapons whose tier declares getLootingBonus() > 0.
    public static void onLootingLevel(LootingLevelEvent event) {
        if (event.getDamageSource() == null) return;
        ItemStack weapon = meleeWeapon(event.getDamageSource());
        if (weapon.isEmpty()) return;
        int bonus = ((ExtrasWeapon) weapon.getItem()).tier().getLootingBonus();
        if (bonus > 0) event.setLootingLevel(event.getLootingLevel() + bonus);
    }

    // Main-hand attribute bonuses from other mods (e.g. Ars Nouveau Spell Power).
    public static void onAttributeModifiers(ItemAttributeModifierEvent event) {
        if (event.getSlotType() != EquipmentSlot.MAINHAND) return;
        if (!(event.getItemStack().getItem() instanceof ExtrasWeapon ew)) return;
        for (ModdedTier.AttributeBonus bonus : ew.tier().attributeBonuses()) {
            Attribute attribute = ModdedTier.attribute(bonus.attribute());
            if (attribute == null) continue;
            String name = "bromax_melees:" + ew.tier().name() + "_" + bonus.attribute();
            event.addModifier(attribute, new AttributeModifier(
                    UUID.nameUUIDFromBytes(name.getBytes(StandardCharsets.UTF_8)), name,
                    bonus.amount(), AttributeModifier.Operation.ADDITION));
        }
    }

    private BonusEvents() {}
}
