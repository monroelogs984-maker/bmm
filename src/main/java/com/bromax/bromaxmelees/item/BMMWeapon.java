package com.bromax.bromaxmelees.item;

import com.bromax.bromaxmelees.weapon.IBMMTier;
import com.bromax.bromaxmelees.weapon.IWeaponCategoryItem;
import com.bromax.bromaxmelees.weapon.WeaponCategory;
import com.bromax.bromaxmelees.weapon.WeaponProfile;
import com.google.common.collect.ImmutableMultimap;
import com.google.common.collect.Multimap;
import net.minecraft.world.entity.EquipmentSlot;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.ai.attributes.Attribute;
import net.minecraft.world.entity.ai.attributes.AttributeModifier;
import net.minecraft.world.entity.ai.attributes.Attributes;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.SwordItem;

/**
 * Base weapon item for all BMM weapons.
 * Stats are driven entirely by WeaponProfile — it is the single source of truth.
 *
 * The attack attributes are built from the exact float values in WeaponProfile
 * (the int-precision SwordItem damage bonus is bypassed).
 */
public class BMMWeapon extends SwordItem implements IWeaponCategoryItem {

    private final WeaponCategory category;
    private final IBMMTier bmmTier;
    private final Multimap<Attribute, AttributeModifier> modifiers;

    public BMMWeapon(WeaponCategory category) {
        this(category, BMMTier.IRON);
    }

    public BMMWeapon(WeaponCategory category, IBMMTier tier) {
        super(tier, Math.max(0, Math.round(effectiveDamage(category, tier) - 1.0f - tier.getAttackDamageBonus())),
                WeaponProfile.get(category).speed - 4.0f, new Properties());
        this.category = category;
        this.bmmTier = tier;
        this.modifiers = buildModifiers(category, tier);
    }

    /** Effective attack damage for this tier: baseDps * dpsModifier / speed. */
    public static float effectiveDamage(WeaponCategory category, IBMMTier tier) {
        WeaponProfile profile = WeaponProfile.get(category);
        return tier.getBaseDps() * profile.dpsModifier / profile.speed;
    }

    public float effectiveDamage() {
        return effectiveDamage(category, bmmTier);
    }

    public IBMMTier getBmmTier() { return bmmTier; }

    @Override
    public boolean hurtEnemy(ItemStack stack, LivingEntity target, LivingEntity attacker) {
        boolean result = super.hurtEnemy(stack, target, attacker);
        if (result && !attacker.level().isClientSide()) {
            bmmTier.applyHitEffect(target, attacker);
        }
        return result;
    }

    @Override
    @SuppressWarnings("deprecation")
    public Multimap<Attribute, AttributeModifier> getDefaultAttributeModifiers(EquipmentSlot slot) {
        return slot == EquipmentSlot.MAINHAND ? modifiers : ImmutableMultimap.of();
    }

    private static Multimap<Attribute, AttributeModifier> buildModifiers(WeaponCategory category, IBMMTier tier) {
        WeaponProfile profile = WeaponProfile.get(category);
        return ImmutableMultimap.<Attribute, AttributeModifier>builder()
                .put(Attributes.ATTACK_DAMAGE, new AttributeModifier(BASE_ATTACK_DAMAGE_UUID, "Weapon modifier",
                        effectiveDamage(category, tier) - 1.0, AttributeModifier.Operation.ADDITION))
                .put(Attributes.ATTACK_SPEED, new AttributeModifier(BASE_ATTACK_SPEED_UUID, "Weapon modifier",
                        profile.speed - 4.0, AttributeModifier.Operation.ADDITION))
                .build();
    }

    @Override
    public WeaponCategory getWeaponCategory() {
        return category;
    }
}
