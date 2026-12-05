package com.bromax.bromaxmelees.item;

import net.minecraftforge.registries.RegistryObject;
import net.minecraft.world.item.Item;

/**
 * Groups all tier variants of one weapon category together.
 * Access tiers via the public fields or via get(BMMTier).
 */
public final class WeaponEntry {

    public final RegistryObject<BMMWeapon> iron;
    public final RegistryObject<BMMWeapon> gold;
    public final RegistryObject<BMMWeapon> diamond;
    public final RegistryObject<BMMWeapon> netherite;

    WeaponEntry(RegistryObject<BMMWeapon> iron,
                RegistryObject<BMMWeapon> gold,
                RegistryObject<BMMWeapon> diamond,
                RegistryObject<BMMWeapon> netherite) {
        this.iron      = iron;
        this.gold      = gold;
        this.diamond   = diamond;
        this.netherite = netherite;
    }

    public RegistryObject<BMMWeapon> get(BMMTier tier) {
        return switch (tier) {
            case IRON      -> iron;
            case GOLD      -> gold;
            case DIAMOND   -> diamond;
            case NETHERITE -> netherite;
        };
    }
}
