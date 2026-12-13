package com.bromax.bromaxmelees;

import com.bromax.bromaxmelees.compat.BHBCompat;
import com.bromax.bromaxmelees.item.BMMBlockEntities;
import com.bromax.bromaxmelees.item.BMMBlocks;
import com.bromax.bromaxmelees.item.BMMCreativeTab;
import com.bromax.bromaxmelees.item.BMMItems;
import com.bromax.bromaxmelees.item.BMMMenuTypes;
import net.neoforged.bus.api.IEventBus;
import net.neoforged.fml.ModContainer;
import net.neoforged.fml.config.ModConfig;
import net.neoforged.fml.common.Mod;
import net.neoforged.fml.event.lifecycle.FMLCommonSetupEvent;

@Mod(BromaxMelees.MOD_ID)
public final class BromaxMelees {

    public static final String MOD_ID = "bromax_melees";

    public static final org.slf4j.Logger LOGGER = com.mojang.logging.LogUtils.getLogger();

    public BromaxMelees(IEventBus modBus, ModContainer container) {
        container.registerConfig(ModConfig.Type.COMMON, com.bromax.bromaxmelees.extras.ExtrasConfig.SPEC);
        modBus.addListener(net.neoforged.fml.event.config.ModConfigEvent.Loading.class, com.bromax.bromaxmelees.extras.ExtrasConfig::onLoad);
        modBus.addListener(net.neoforged.fml.event.config.ModConfigEvent.Reloading.class, com.bromax.bromaxmelees.extras.ExtrasConfig::onLoad);
        BMMBlocks.BLOCKS.register(modBus);
        BMMBlockEntities.BLOCK_ENTITIES.register(modBus);
        BMMMenuTypes.MENUS.register(modBus);
        BMMItems.ITEMS.register(modBus);
        BMMCreativeTab.TABS.register(modBus);
        com.bromax.bromaxmelees.extras.Extras.init(modBus);
        modBus.addListener(this::setup);
    }

    private void setup(FMLCommonSetupEvent event) {
        if (BHBCompat.isPresent()) {
            BHBCompat.register();
        }
    }
}
