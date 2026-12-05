package com.bromax.bromaxmelees.weapon;

/**
 * The 4 core weapon traits. Each trait has 1–3 levels. Weapons carry 2–4 traits total.
 * Traits are broadly distributed so players learn them once and they apply everywhere.
 *
 * AP  — Armor Piercing:  gets back part of the damage the target's armor blocked
 *          AP1: 20%    AP2: 45%    AP3: 70%
 *
 * TH  — Two-Handed:     damage bonus when the offhand slot is empty
 *          TH1: +5%    TH2: +11%   TH3: +16%
 *
 * HS  — Hard Strike:    movement speed reduction on hit (an attribute, NOT a potion effect)
 *          HS1: −20% for 1.5s    HS2: −40% for 1.7s    HS3: −50% for 2.0s
 *
 * R   — Rageful:        finishes off a non-boss left below a multiple of the weapon's damage
 *          R1: 0.4×    R2: 0.8×    R3: 1.2×
 */
public enum WeaponTrait {

    AP(3),
    TH(3),
    HS(3),
    R(3);

    public final int maxLevel;

    WeaponTrait(int maxLevel) {
        this.maxLevel = maxLevel;
    }

    public record Instance(WeaponTrait trait, int level) {
        public Instance {
            if (level < 1 || level > trait.maxLevel)
                throw new IllegalArgumentException(trait + " level must be 1–" + trait.maxLevel + ", got " + level);
        }
    }

    public Instance at(int level) {
        return new Instance(this, level);
    }
}
