package com.bromax.bromaxmelees;

import net.minecraftforge.eventbus.api.IEventBus;
import net.minecraftforge.fml.common.Mod;
import net.minecraftforge.fml.event.lifecycle.FMLCommonSetupEvent;
import net.minecraftforge.fml.javafmlmod.FMLJavaModLoadingContext;
import com.bromax.bromaxmelees.compat.BHBCompat;
import com.bromax.bromaxmelees.item.BMMBlockEntities;
import com.bromax.bromaxmelees.item.BMMBlocks;
import com.bromax.bromaxmelees.item.BMMCreativeTab;
import com.bromax.bromaxmelees.item.BMMItems;
import com.bromax.bromaxmelees.item.BMMMenuTypes;

@Mod(BromaxMelees.MOD_ID)
public final class BromaxMelees {

    public static final String MOD_ID = "bromax_melees";

    public static final org.slf4j.Logger LOGGER = com.mojang.logging.LogUtils.getLogger();

    public BromaxMelees() {
        IEventBus modBus = FMLJavaModLoadingContext.get().getModEventBus();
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
