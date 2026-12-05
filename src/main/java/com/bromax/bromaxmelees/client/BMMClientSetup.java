package com.bromax.bromaxmelees.client;

import com.bromax.bromaxmelees.BromaxMelees;
import com.bromax.bromaxmelees.client.screen.WeaponryRackScreen;
import com.bromax.bromaxmelees.item.BMMMenuTypes;
import net.minecraft.client.gui.screens.MenuScreens;
import net.minecraftforge.api.distmarker.Dist;
import net.minecraftforge.eventbus.api.SubscribeEvent;
import net.minecraftforge.fml.common.Mod;
import net.minecraftforge.fml.event.lifecycle.FMLClientSetupEvent;

@Mod.EventBusSubscriber(modid = BromaxMelees.MOD_ID, bus = Mod.EventBusSubscriber.Bus.MOD, value = Dist.CLIENT)
public final class BMMClientSetup {

    @SubscribeEvent
    public static void onClientSetup(FMLClientSetupEvent event) {
        event.enqueueWork(() -> MenuScreens.register(BMMMenuTypes.WEAPONRY_RACK.get(), WeaponryRackScreen::new));
    }

    private BMMClientSetup() {}
}
