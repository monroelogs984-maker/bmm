package com.bromax.bromaxmelees.extras.compat;

import com.bromax.bromaxmelees.extras.compat.ars.ArsEnchantersWeapon;
import com.bromax.bromaxmelees.extras.item.ExtrasItems;
import com.bromax.bromaxmelees.extras.tier.ModdedTier;
import net.minecraftforge.eventbus.api.IEventBus;
import net.minecraftforge.fml.ModList;

public final class ArsNouveauCompat {

    // Enchanter's Sword: Tiers.NETHERITE with +3 → 8 dmg at speed 1.6 → baseDps=12.8; 2031 uses ×3.
    // Bonuses mirror EnchantersSword:
    //   - +4 Spell Power while held (PerkAttributes.SPELL_DAMAGE_BONUS)
    //   - inscribe an effect-only spell at the Scribes Table; it's cast with Touch on every hit
    static final ModdedTier ENCHANTERS = new ModdedTier(
            "enchanters_", 4,
            6093, 9.0f, 15, 12.8f,
            "minecraft", "netherite_ingot")
            .attribute("ars_nouveau", "ars_nouveau.perk.spell_damage", 4.0)
            .bonusLines(2);

    public static void register(IEventBus modBus) {
        if (!ModList.get().isLoaded("ars_nouveau")) return;
        ExtrasItems.addTiers(ArsEnchantersWeapon::new, ENCHANTERS);
    }

    private ArsNouveauCompat() {}
}
