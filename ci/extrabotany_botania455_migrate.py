from pathlib import Path

ROOTS = [Path('Xplat/src/main/java'), Path('NeoForge/src/main/java')]

REPLACEMENTS = {
    # BotaniaItems materials/components
    'BotaniaItems.manaSteel': 'BotaniaItems.MANASTEEL_INGOT',
    'BotaniaItems.manaPearl': 'BotaniaItems.MANA_PEARL',
    'BotaniaItems.manaDiamond': 'BotaniaItems.MANA_DIAMOND',
    'BotaniaItems.livingwoodTwig': 'BotaniaItems.LIVINGWOOD_TWIG',
    'BotaniaItems.terrasteel': 'BotaniaItems.TERRASTEEL_INGOT',
    'BotaniaItems.lifeEssence': 'BotaniaItems.GAIA_SPIRIT',
    'BotaniaItems.redstoneRoot': 'BotaniaItems.REDSTONE_ROOT',
    'BotaniaItems.elementium': 'BotaniaItems.ELEMENTIUM_INGOT',
    'BotaniaItems.pixieDust': 'BotaniaItems.PIXIE_DUST',
    'BotaniaItems.dragonstone': 'BotaniaItems.DRAGONSTONE',
    'BotaniaItems.dreamwoodTwig': 'BotaniaItems.DREAMWOOD_TWIG',
    'BotaniaItems.gaiaIngot': 'BotaniaItems.GAIA_INGOT',
    'BotaniaItems.manaString': 'BotaniaItems.MANA_INFUSED_STRING',
    'BotaniaItems.terrasteelNugget': 'BotaniaItems.TERRASTEEL_NUGGET',
    'BotaniaItems.manaweaveCloth': 'BotaniaItems.MANAWEAVE_CLOTH',
    'BotaniaItems.manaPowder': 'BotaniaItems.MANA_POWDER',
    'BotaniaItems.manaQuartz': 'BotaniaItems.MANA_QUARTZ',
    'BotaniaItems.lensNormal': 'BotaniaItems.MANA_LENS',
    'BotaniaItems.lensWarp': 'BotaniaItems.WARP_LENS',

    # Runes
    'BotaniaItems.runeWater': 'BotaniaItems.RUNE_OF_WATER',
    'BotaniaItems.runeFire': 'BotaniaItems.RUNE_OF_FIRE',
    'BotaniaItems.runeEarth': 'BotaniaItems.RUNE_OF_EARTH',
    'BotaniaItems.runeAir': 'BotaniaItems.RUNE_OF_AIR',
    'BotaniaItems.runeSpring': 'BotaniaItems.RUNE_OF_SPRING',
    'BotaniaItems.runeSummer': 'BotaniaItems.RUNE_OF_SUMMER',
    'BotaniaItems.runeAutumn': 'BotaniaItems.RUNE_OF_AUTUMN',
    'BotaniaItems.runeWinter': 'BotaniaItems.RUNE_OF_WINTER',
    'BotaniaItems.runeMana': 'BotaniaItems.RUNE_OF_MANA',
    'BotaniaItems.runeLust': 'BotaniaItems.RUNE_OF_LUST',
    'BotaniaItems.runeGluttony': 'BotaniaItems.RUNE_OF_GLUTTONY',
    'BotaniaItems.runeGreed': 'BotaniaItems.RUNE_OF_GREED',
    'BotaniaItems.runeSloth': 'BotaniaItems.RUNE_OF_SLOTH',
    'BotaniaItems.runeWrath': 'BotaniaItems.RUNE_OF_WRATH',
    'BotaniaItems.runeEnvy': 'BotaniaItems.RUNE_OF_ENVY',
    'BotaniaItems.runePride': 'BotaniaItems.RUNE_OF_PRIDE',

    # Petals
    'BotaniaItems.whitePetal': 'BotaniaItems.WHITE_MYSTICAL_PETAL',
    'BotaniaItems.orangePetal': 'BotaniaItems.ORANGE_MYSTICAL_PETAL',
    'BotaniaItems.magentaPetal': 'BotaniaItems.MAGENTA_MYSTICAL_PETAL',
    'BotaniaItems.lightBluePetal': 'BotaniaItems.LIGHT_BLUE_MYSTICAL_PETAL',
    'BotaniaItems.yellowPetal': 'BotaniaItems.YELLOW_MYSTICAL_PETAL',
    'BotaniaItems.limePetal': 'BotaniaItems.LIME_MYSTICAL_PETAL',
    'BotaniaItems.pinkPetal': 'BotaniaItems.PINK_MYSTICAL_PETAL',
    'BotaniaItems.grayPetal': 'BotaniaItems.GRAY_MYSTICAL_PETAL',
    'BotaniaItems.lightGrayPetal': 'BotaniaItems.LIGHT_GRAY_MYSTICAL_PETAL',
    'BotaniaItems.cyanPetal': 'BotaniaItems.CYAN_MYSTICAL_PETAL',
    'BotaniaItems.purplePetal': 'BotaniaItems.PURPLE_MYSTICAL_PETAL',
    'BotaniaItems.bluePetal': 'BotaniaItems.BLUE_MYSTICAL_PETAL',
    'BotaniaItems.brownPetal': 'BotaniaItems.BROWN_MYSTICAL_PETAL',
    'BotaniaItems.greenPetal': 'BotaniaItems.GREEN_MYSTICAL_PETAL',
    'BotaniaItems.redPetal': 'BotaniaItems.RED_MYSTICAL_PETAL',
    'BotaniaItems.blackPetal': 'BotaniaItems.BLACK_MYSTICAL_PETAL',

    # Equipment / relics / brewing
    'BotaniaItems.elementiumSword': 'BotaniaItems.ELEMENTIUM_SWORD',
    'BotaniaItems.thunderSword': 'BotaniaItems.THUNDERCALLER',
    'BotaniaItems.terraSword': 'BotaniaItems.TERRA_BLADE',
    'BotaniaItems.manasteelHelm': 'BotaniaItems.MANASTEEL_HELMET',
    'BotaniaItems.manasteelChest': 'BotaniaItems.MANASTEEL_CHESTPLATE',
    'BotaniaItems.manasteelLegs': 'BotaniaItems.MANASTEEL_LEGGINGS',
    'BotaniaItems.manasteelBoots': 'BotaniaItems.MANASTEEL_BOOTS',
    'BotaniaItems.terrasteelHelm': 'BotaniaItems.TERRASTEEL_HELMET',
    'BotaniaItems.terrasteelChest': 'BotaniaItems.TERRASTEEL_CHESTPLATE',
    'BotaniaItems.terrasteelLegs': 'BotaniaItems.TERRASTEEL_LEGGINGS',
    'BotaniaItems.terrasteelBoots': 'BotaniaItems.TERRASTEEL_BOOTS',
    'BotaniaItems.manaRingGreater': 'BotaniaItems.GREATER_BAND_OF_MANA',
    'BotaniaItems.manaRing': 'BotaniaItems.BAND_OF_MANA',
    'BotaniaItems.dice': 'BotaniaItems.DICE_OF_FATE',
    'BotaniaItems.infiniteFruit': 'BotaniaItems.FRUIT_OF_GRISAIA',
    'BotaniaItems.blackerLotus': 'BotaniaItems.BLACKER_LOTUS',
    'BotaniaItems.lexicon': 'BotaniaItems.LEXICA_BOTANIA',
    'BotaniaItems.twigWand': 'BotaniaItems.WAND_OF_THE_FOREST',
    # Botania 455 replaced the old Ender Air bottle item with Ender Essence items.
    'BotaniaItems.enderAirBottle': 'BotaniaItems.PURE_ENDER_ESSENCE',
    'BotaniaItems.brewFlask': 'BotaniaItems.BREW_FLASK',
    'BotaniaItems.flask': 'BotaniaItems.ALFGLASS_FLASK',

    # Blocks
    'BotaniaBlocks.livingrockSlab': 'BotaniaBlocks.LIVINGROCK_SLAB',
    'BotaniaBlocks.livingrock': 'BotaniaBlocks.LIVINGROCK',
    'BotaniaBlocks.livingwood': 'BotaniaBlocks.LIVINGWOOD',
    'BotaniaBlocks.naturaPylon': 'BotaniaBlocks.NATURA_PYLON',
    'BotaniaBlocks.gaiaPylon': 'BotaniaBlocks.GAIA_PYLON',
    'BotaniaBlocks.shimmerrock': 'BotaniaBlocks.SHIMMERROCK',
    'BotaniaBlocks.alchemyCatalyst': 'BotaniaBlocks.ALCHEMY_CATALYST',
    'BotaniaBlocks.conjurationCatalyst': 'BotaniaBlocks.CONJURATION_CATALYST',
    'BotaniaBlocks.daffomillFloating': 'BotaniaBlocks.FLOATING_DAFFOMILL',
    'BotaniaBlocks.daffomill': 'BotaniaBlocks.DAFFOMILL',
    'BotaniaBlocks.infusedGrass': 'BotaniaBlocks.INFUSED_GRASS_BLOCK',
    'BotaniaBlocks.manaPool': 'BotaniaBlocks.MANA_POOL',
    'BotaniaBlocks.manaGlass': 'BotaniaBlocks.MANAGLASS',
    'BotaniaBlocks.creativePool': 'BotaniaBlocks.CREATIVE_MANA_POOL',
    'BotaniaBlocks.dilutedPool': 'BotaniaBlocks.DILUTED_MANA_POOL',
    'BotaniaBlocks.fabulousPool': 'BotaniaBlocks.FABULOUS_MANA_POOL',
    'BotaniaBlocks.manaSpreader': 'BotaniaBlocks.MANA_SPREADER',
    'BotaniaBlocks.redstoneSpreader': 'BotaniaBlocks.PULSE_MANA_SPREADER',
    'BotaniaBlocks.elvenSpreader': 'BotaniaBlocks.ELVEN_MANA_SPREADER',
    'BotaniaBlocks.gaiaSpreader': 'BotaniaBlocks.GAIA_MANA_SPREADER',
    'BotaniaBlocks.pistonRelay': 'BotaniaBlocks.FORCE_RELAY',
    'BotaniaBlocks.pureDaisy': 'BotaniaBlocks.PURE_DAISY',

    # Brew/sounds/tags
    'BotaniaBrews.fallbackBrew': 'BotaniaBrews.FALLBACK',
    'BotaniaSounds.ding': 'BotaniaSounds.DING',
    'BotaniaSounds.gaiaSummon': 'BotaniaSounds.GAIA_SUMMON',
    'BotaniaSounds.gaiaTeleport': 'BotaniaSounds.GAIA_TELEPORT',
    'BotaniaSounds.missile': 'BotaniaSounds.MISSILE',
    'BotaniaSounds.terraBlade': 'BotaniaSounds.TERRABLADE',
    'BotaniaSounds.equipManaweave': 'BotaniaSounds.EQUIP_MANAWEAVE',
    'BotaniaSounds.gaiaDeath': 'BotaniaSounds.GAIA_DEATH',
    'BotaniaSounds.musicGaiaBoss2': 'BotaniaSounds.MUSIC_GAIA_BOSS_2',
    'BotaniaSounds.gaiaTrap': 'BotaniaSounds.GAIA_TRAP',
    'BotaniaSounds.terraPickMode': 'BotaniaSounds.TERRA_SHATTERER_MODE',
    'BotaniaTags.Blocks.DOUBLE_MYSTICAL_FLOWERS': 'BotaniaTags.Blocks.TALL_MYSTICAL_FLOWERS',
    'BotaniaTags.Blocks.MYSTICAL_FLOWERS': 'BotaniaTags.Blocks.SMALL_MYSTICAL_FLOWERS',
    'BotaniaTags.Blocks.SHINY_FLOWERS': 'BotaniaTags.Blocks.GLIMMERING_FLOWERS',
    'BotaniaTags.Items.DOUBLE_MYSTICAL_FLOWERS': 'BotaniaTags.Items.TALL_MYSTICAL_FLOWERS',
    'BotaniaTags.Items.MYSTICAL_FLOWERS': 'BotaniaTags.Items.SMALL_MYSTICAL_FLOWERS',

    # Renamed classes/provider internals
    'BotaniaMushroomBlock': 'ShimmeringMushroomBlock',
    'LibBlockNames.STAIR_SUFFIX': 'LibBlockNames.STAIRS_SUFFIX',
    'this.blockstates.add(': 'this.blockStateGenerators.add(',
    'BotaniaBlocks.FLOATING_PROPS': 'BlockBehaviour.Properties.ofFullCopy(BotaniaBlocks.WHITE_FLOATING_FLOWER)',
}

changed = []
# Replace the most specific/longest identifiers first. Several old Botania names are
# prefixes of other names (e.g. terrassteel vs terrasteelHelm), so insertion order is unsafe.
ordered_replacements = sorted(REPLACEMENTS.items(), key=lambda pair: len(pair[0]), reverse=True)

for root in ROOTS:
    for path in root.rglob('*.java'):
        old = path.read_text(encoding='utf-8')
        new = old
        for a, b in ordered_replacements:
            new = new.replace(a, b)

        new = new.replace(
            'import static vazkii.botania.common.lib.LibBlockNames.STAIR_SUFFIX;',
            'import static vazkii.botania.common.lib.LibBlockNames.STAIRS_SUFFIX;')
        new = new.replace(' + STAIR_SUFFIX', ' + STAIRS_SUFFIX')

        # Botania 455 removed XplatAbstractions.isForge(). ExtraBotany already has a loader enum.
        new = new.replace(
            'EXplatAbstractions.INSTANCE.isForge() ? "forge" : "fabric"',
            'EXplatAbstractions.INSTANCE.getModLoader().getSerializedName()')

        # TooltipHandler.addOnShift now takes TooltipFlag before the Runnable.
        new = new.replace(
            'TooltipHandler.addOnShift(list, () -> addInformation(stack, null, list, flags));',
            'TooltipHandler.addOnShift(list, flags, () -> addInformation(stack, null, list, flags));')

        # ManaBurst.entity() is Projectile in Botania 455, not ThrowableProjectile.
        if 'burst.entity()' in new:
            new = new.replace('ThrowableProjectile burstEntity = burst.entity();',
                              'Projectile burstEntity = burst.entity();')
            new = new.replace('ThrowableProjectile entity = burst.entity();',
                              'Projectile entity = burst.entity();')
            if 'ThrowableProjectile' not in new.replace('import net.minecraft.world.entity.projectile.ThrowableProjectile;', ''):
                new = new.replace('import net.minecraft.world.entity.projectile.ThrowableProjectile;',
                                  'import net.minecraft.world.entity.projectile.Projectile;')
            elif 'Projectile ' in new and 'import net.minecraft.world.entity.projectile.Projectile;' not in new:
                marker = 'import net.minecraft.world.entity.projectile.ThrowableProjectile;'
                new = new.replace(marker, marker + '\nimport net.minecraft.world.entity.projectile.Projectile;')

        # BaseBrewItem constructor changed to (int drinkSpeed, Supplier<Item> baseItem, Properties builder).
        new = new.replace(
            'super(builder.component(BotaniaDataComponents.MAX_USES, swigs)\n'
            '\t\t\t\t.component(BotaniaDataComponents.REMAINING_USES, swigs), drinkSpeed, baseItem);',
            'super(drinkSpeed, baseItem, builder.component(BotaniaDataComponents.MAX_USES, swigs)\n'
            '\t\t\t\t.component(BotaniaDataComponents.REMAINING_USES, swigs));')
        new = new.replace(
            'super(properties.component(BotaniaDataComponents.MAX_USES, swigs)\n'
            '\t\t\t\t.component(BotaniaDataComponents.REMAINING_USES, swigs), drinkSpeed, baseItem);',
            'super(drinkSpeed, baseItem, properties.component(BotaniaDataComponents.MAX_USES, swigs)\n'
            '\t\t\t\t.component(BotaniaDataComponents.REMAINING_USES, swigs));')

        if new != old:
            path.write_text(new, encoding='utf-8')
            changed.append(str(path))

print(f'Botania 455 migration changed {len(changed)} Java files')
for path in changed:
    print(path)
