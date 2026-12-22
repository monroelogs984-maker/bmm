package com.bromax.bromaxmelees.extras;

import com.bromax.bromaxmelees.BromaxMelees;
import com.bromax.bromaxmelees.extras.client.ExtrasTooltips;
import com.bromax.bromaxmelees.extras.compat.*;
import com.bromax.bromaxmelees.extras.event.BonusEvents;
import com.bromax.bromaxmelees.extras.item.ExtrasCreativeTab;
import com.bromax.bromaxmelees.extras.item.ExtrasItems;
import net.minecraft.resources.ResourceLocation;
import net.neoforged.api.distmarker.Dist;
import net.neoforged.bus.api.EventPriority;
import net.neoforged.bus.api.IEventBus;
import net.neoforged.fml.loading.FMLEnvironment;
import net.neoforged.neoforge.common.NeoForge;

/** Weapons in other mods' materials (formerly the separate BMM Extras mod). */
public final class Extras {

    /** Namespace of the old addon: its item ids are aliased so existing worlds keep their weapons. */
    private static final String OLD_ID = "bmm_extras";

    public static void init(IEventBus modBus) {
        // Each compat registers its materials only when the source mod is present
        TwilightForestCompat.register();
        UndergardenCompat.register();
        BetterEndCompat.register();
        BetterNetherCompat.register();
        PrimalMagickCompat.register();
        WyrmroostCompat.register();
        DruidcraftCompat.register();
        MythicUpgradesCompat.register();
        GoetyCompat.register();
        AbyssborneCompat.register();
        GaiaCompat.register();
        ArsNouveauCompat.register(modBus);
        UnusualFishCompat.register();
        RootsCompat.register();
        CommonMetalsCompat.register();
        EternalStarlightCompat.register();
        MysticalAgricultureCompat.register();
        EmbersCompat.register();
        BotaniaCompat.register();
        IceAndFireCompat.register();
        ThaumaturgeCompat.register();
        ThaumaturgicTinkererCompat.register();
        TheAbyssCompat.register();
        RootsWardedCompat.register();
        BetterNetherDiamondCompat.register();   // 2.2.0
        AstralSorceryCompat.register();
        IceAndFireElementalCompat.register();
        PestilenceCompat.register();
        VanillaGemsCompat.register();

        for (var entry : java.util.List.copyOf(ExtrasItems.ITEMS.getEntries())) {
            String path = entry.getId().getPath();
            ExtrasItems.ITEMS.addAlias(ResourceLocation.fromNamespaceAndPath(OLD_ID, path), entry.getId());
        }

        ExtrasItems.ITEMS.register(modBus);
        ExtrasCreativeTab.TABS.register(modBus);

        NeoForge.EVENT_BUS.addListener(BonusEvents::onIncomingDamage);
        NeoForge.EVENT_BUS.addListener(BonusEvents::onDamagePost);
        NeoForge.EVENT_BUS.addListener(BonusEvents::onEnchantmentLevel);
        NeoForge.EVENT_BUS.addListener(BonusEvents::onAttributeModifiers);
        if (FMLEnvironment.dist == Dist.CLIENT) {
            NeoForge.EVENT_BUS.addListener(EventPriority.LOW, ExtrasTooltips::onItemTooltip);
        }
    }

    private Extras() {}
}
