package com.bromax.bromaxmelees.extras;

import com.bromax.bromaxmelees.extras.client.ExtrasTooltips;
import com.bromax.bromaxmelees.extras.compat.*;
import com.bromax.bromaxmelees.extras.event.BonusEvents;
import com.bromax.bromaxmelees.extras.item.ExtrasCreativeTab;
import com.bromax.bromaxmelees.extras.item.ExtrasItems;
import net.minecraftforge.api.distmarker.Dist;
import net.minecraftforge.common.MinecraftForge;
import net.minecraftforge.eventbus.api.EventPriority;
import net.minecraftforge.eventbus.api.IEventBus;
import net.minecraftforge.fml.loading.FMLEnvironment;

/** Weapons in other mods' materials (formerly the separate BMM Extras mod). */
public final class Extras {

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
        GaiaCompat.register();
        ArsNouveauCompat.register(modBus);
        UnusualFishCompat.register();
        CommonMetalsCompat.register();
        EternalStarlightCompat.register();
        MysticalAgricultureCompat.register();
        VanillaGemsCompat.register();

        ExtrasItems.ITEMS.register(modBus);
        ExtrasCreativeTab.TABS.register(modBus);

        MinecraftForge.EVENT_BUS.addListener(BonusEvents::onHurt);
        // last, so the amount handed to on-hit effects is what actually lands
        MinecraftForge.EVENT_BUS.addListener(EventPriority.LOWEST, BonusEvents::onDamage);
        MinecraftForge.EVENT_BUS.addListener(BonusEvents::onServerTick);
        MinecraftForge.EVENT_BUS.addListener(BonusEvents::onLootingLevel);
        MinecraftForge.EVENT_BUS.addListener(BonusEvents::onAttributeModifiers);
        if (FMLEnvironment.dist == Dist.CLIENT) {
            MinecraftForge.EVENT_BUS.addListener(EventPriority.LOW, ExtrasTooltips::onItemTooltip);
        }
    }

    private Extras() {}
}
