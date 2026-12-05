package com.bromax.bromaxmelees.extras.compat;

import com.bromax.bromaxmelees.extras.item.ExtrasItems;
import com.bromax.bromaxmelees.extras.tier.ModdedTier;
import net.minecraftforge.fml.ModList;

public final class GaiaCompat {

    // GaiaToolMaterials — plain BasicGaiaSwordItem swords, no bonuses. Sword damage = 1 + 3 + tier bonus.
    // Gaia's incorrect_for_* tags resolve to these vanilla tags.

    // Agate (wood-equivalent): 150 uses, 2.5 speed, +1 → 5 dmg → baseDps=8.0
    static final ModdedTier AGATE = new ModdedTier(
            "agate_", 1,
            450, 2.5f, 5, 8.0f)
            .repairTag("gaiadimension", "agate_tiles");

    // Euclase: 3000 uses, 4.0 speed, +2 → 6 dmg → baseDps=9.6
    static final ModdedTier EUCLASE = new ModdedTier(
            "euclase_", 2,
            9000, 4.0f, 10, 9.6f,
            "gaiadimension", "euclase");

    // Carnelian: 2500 uses, 5.0 speed, +3 → 7 dmg → baseDps=11.2
    static final ModdedTier CARNELIAN = new ModdedTier(
            "carnelian_", 3,
            7500, 5.0f, 10, 11.2f,
            "gaiadimension", "carnelian");

    // Benitoite: Gaia sword 6.0 -> 7 dmg -> 11.2
    static final ModdedTier BENITOITE = new ModdedTier(
            "benitoite_", 3,
            10500, 5.0f, 10, 11.2f,
            "gaiadimension", "benitoite");

    // Sugilite: Gaia sword 4.5 -> 5.5 dmg -> 8.8
    static final ModdedTier SUGILITE = new ModdedTier(
            "sugilite_", 2,
            2400, 4.0f, 10, 8.8f,
            "gaiadimension", "sugilite");

    static final ModdedTier PROUSTITE = new ModdedTier(
            "proustite_", 2,
            3600, 4.0f, 10, 9.6f,
            "gaiadimension", "proustite");

    static final ModdedTier DIOPSIDE = new ModdedTier(
            "diopside_", 3,
            5400, 5.0f, 10, 11.2f,
            "gaiadimension", "diopside");

    public static void register() {
        if (!ModList.get().isLoaded("gaiadimension")) return;
        ExtrasItems.addTiers(AGATE, EUCLASE, CARNELIAN, BENITOITE, SUGILITE, PROUSTITE, DIOPSIDE);
    }

    private GaiaCompat() {}
}
