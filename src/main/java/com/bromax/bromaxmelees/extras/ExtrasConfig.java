package com.bromax.bromaxmelees.extras;

import net.neoforged.fml.event.config.ModConfigEvent;
import net.neoforged.neoforge.common.ModConfigSpec;

import java.util.List;
import java.util.Set;

/**
 * Common config (config/bromax_melees-common.toml). Modpacks can switch off the bonus of single materials
 * (damage modifier, on-hit effect, inventory effect, attribute bonus and its tooltip lines), e.g. when the pack
 * gives that material its own bonus. Stats, durability and recipes are unaffected.
 */
public final class ExtrasConfig {

    public static final ModConfigSpec SPEC;
    private static final ModConfigSpec.ConfigValue<List<? extends String>> DISABLED_BONUSES;
    private static volatile Set<String> disabled = Set.of();

    static {
        ModConfigSpec.Builder b = new ModConfigSpec.Builder();
        DISABLED_BONUSES = b.comment("Materials whose bonus is switched off, by material name, e.g. [\"silver\", \"knightmetal\"]")
                .defineListAllowEmpty("disabledMaterialBonuses", List.of(), () -> "", o -> o instanceof String);
        SPEC = b.build();
    }

    public static boolean bonusDisabled(String material) {
        return disabled.contains(material);
    }

    public static void onLoad(ModConfigEvent event) {
        if (event.getConfig().getSpec() == SPEC) disabled = Set.copyOf(DISABLED_BONUSES.get());
    }

    private ExtrasConfig() {}
}
