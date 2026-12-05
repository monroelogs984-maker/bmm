package com.bromax.bromaxmelees.extras.compat;

import com.bromax.bromaxmelees.extras.item.ExtrasItems;
import com.bromax.bromaxmelees.extras.tier.ModdedTier;
import net.minecraftforge.fml.ModList;

/**
 * Eternal Starlight tiers. Sword damage = ES sword attack + 1 (player base), baseDps = damage x 1.6.
 * Uses are 3x ES's tool durability. Flowglaze and Starfire are smithing upgrades, as in ES itself
 * (Glacite -> Flowglaze, Thermal Springstone -> Starfire).
 */
public final class EternalStarlightCompat {

    private static final String ES = "eternal_starlight";

    // ES sword 5.0 -> 6 dmg -> 9.6 (iron level)
    static final ModdedTier AMARAMBER = new ModdedTier("amaramber_", 2,
            750, 6.0f, 14, 9.6f).repairTag("forge", "ingots/amaramber");
    static final ModdedTier DEEPSILVER = new ModdedTier("deepsilver_", 2,
            2400, 7.0f, 14, 9.6f).repairTag("forge", "ingots/deepsilver");
    static final ModdedTier MALARITE = new ModdedTier("malarite_", 2,
            1200, 6.5f, 14, 9.6f).repairTag("forge", "gems/malarite");
    static final ModdedTier THERMAL_SPRINGSTONE = new ModdedTier("thermal_springstone_", 2,
            1200, 6.5f, 12, 9.6f).repairTag("forge", "ingots/thermal_springstone");

    // ES sword 5.5 -> 6.5 dmg -> 10.4
    static final ModdedTier GLACITE = new ModdedTier("glacite_", 3,
            1500, 7.0f, 15, 10.4f).repairTag("forge", "gems/glacite");
    static final ModdedTier FLOWGLAZE = new ModdedTier("flowglaze_", 3,
            3000, 8.0f, 15, 10.4f, ES, "flowglaze");
    static final ModdedTier STARFIRE = new ModdedTier("starfire_", 3,
            3000, 8.0f, 15, 10.4f, ES, "starfire");

    // ES sword 7.0 -> 8 dmg -> 12.8 (netherite level)
    static final ModdedTier UNREALIUM = new ModdedTier("unrealium_", 4,
            3600, 9.0f, 16, 12.8f).repairTag("forge", "ingots/unrealium");
    static final ModdedTier STARLIT_DIAMOND = new ModdedTier("starlit_diamond_", 4,
            7500, 9.0f, 18, 12.8f).repairTag("forge", "gems/starlit_diamond");

    public static void register() {
        if (!ModList.get().isLoaded(ES)) return;
        ExtrasItems.addTiers(AMARAMBER, DEEPSILVER, MALARITE, THERMAL_SPRINGSTONE, GLACITE, FLOWGLAZE, STARFIRE,
                UNREALIUM, STARLIT_DIAMOND);
    }

    private EternalStarlightCompat() {}
}
