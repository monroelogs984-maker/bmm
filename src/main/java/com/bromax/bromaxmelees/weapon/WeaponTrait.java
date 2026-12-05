package com.bromax.bromaxmelees.weapon;

/**
 * The 4 core weapon traits. Each trait has 1–3 levels. Weapons carry 2–4 traits total.
 * Traits are broadly distributed so players learn them once and they apply everywhere.
 *
 * AP  — Armor Piercing:  gets back part of the damage the target's armor blocked
 *          AP1: 15%    AP2: 35%    AP3: 60%
 *
 * TH  — Two-Handed:     damage bonus when the offhand slot is empty
 *          TH1: +15%   TH2: +25%   TH3: +35%
 *
 * HS  — Hard Strike:    movement speed reduction on hit (an attribute, NOT a potion effect)
 *          HS1: −20% for 1.8s    HS2: −35% for 2.0s    HS3: −55% for 2.1s
 *
 * R   — Rageful:        finishes off a non-boss left below a multiple of the weapon's damage
 *          R1: 0.5×    R2: 1.0×    R3: 1.6×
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
