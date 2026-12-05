package com.bromax.bromaxmelees.extras.compat;

import com.bromax.bromaxmelees.extras.item.ExtrasItems;
import com.bromax.bromaxmelees.extras.tier.ModdedTier;

/**
 * Emerald and Lapis, using Opposing Force's tool tiers (always registered: vanilla materials).
 * Emerald = diamond stats (1561 uses x3). Lapis = weak but highly enchantable (OF: 200 uses, +0 damage,
 * enchantability 25), set at BMM's wood-equivalent floor like Agate.
 */
public final class VanillaGemsCompat {

    static final ModdedTier EMERALD = new ModdedTier("emerald_", 3,
            4683, 8.0f, 15, 11.2f, "minecraft", "emerald");
    static final ModdedTier LAPIS = new ModdedTier("lapis_", 1,
            600, 7.0f, 25, 8.0f, "minecraft", "lapis_lazuli");

    public static void register() {
        ExtrasItems.addTiers(EMERALD, LAPIS);
    }

    private VanillaGemsCompat() {}
}
