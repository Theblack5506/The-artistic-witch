# Runtime map

main.py starts game.engine.App. Its screen state controls menu, help, calibration, training, battle, pause and results. The camera thread keeps one timestamped frame. The display thread checks for a fresh timestamp before processing a frame. Switching back to the menu releases capture.

vision/camera handles capture. preprocessing, segmentation, morphology and components isolate marker candidates. Each tracking instance owns a trajectory recorder. recognition calls features, chain_code and utils/geometry. A completed stroke produces a spell name or rejection. calibration edits parameters in config.py backed by data/*.json.

game/engine routes spell names from either tracker or keyboard to combat. player owns health, mana and timers. spells and cooldowns define costs and eligibility. projectile and collision handle flight and contact. Combat resolves all hits before choosing a winner. round_manager counts wins. states defines screens. wizard defines pose timing.

graphics/renderer combines background, stickman, animations and effects. magic_circle, particles, glow and trails draw individual effects with the palette in colors. utils/interpolation smooths poses. utils/helpers caches fonts and positions text. ui/hud composes spell_indicator and camera_preview. The remaining ui modules each draw one screen.

The 1280 by 720 canvas scales into the window with letterboxing. Rendering targets 60 FPS. The capture rate, processing load and system performance determine the actual rate. Reduced effects skips bloom and reflections. The debug lab pauses the combat clock while leaving recognition active. Heating up an effect or changing the frame rate does not determine how much damage it deals.
