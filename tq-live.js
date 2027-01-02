(function(){
const ROWS=[["ARROWHEAD CINEPOINT AUDIO VISUAL RENTAL", "", "", "", "", "", "", "WEBSITE SPECS LINE (short, shown on the website)"], ["Equipment and Crew Rate Card 2026", "", "", "", "", "", "", ""], ["HOW TO READ THIS LIST", "", "", "", "", "", "", ""], ["Find gear: tap a category, or search (e.g. FX6, Nanlite, C-stand).", "", "", "", "", "", "", ""], ["Build your list: tap + Add, or paste a gear list.", "", "", "", "", "", "", ""], ["Send it: open My list, add your dates, then send it to our Messenger page.", "", "", "", "", "", "", ""], ["Rates: per 14-hour shoot day in Philippine Peso. Gear goes out with an operator. Crew rates are in the Crew section.", "", "", "", "", "", "", ""], ["Students: 50% off equipment with a valid school ID.", "", "", "", "", "", "", ""], ["Questions or need a custom package? Message us on Facebook Messenger and we will put it together for you.", "", "", "", "", "", "", ""], ["CONTENTS (click to jump)", "", "", "", "", "", "", ""], ["Cameras", "Lenses", "Lens Adapters", "Focus, Matteboxes and Filters", "Camera Support", "Gimbals and Stabilizers", "Vehicle Rigs", ""], ["Video Village", "Lighting", "Light Shaping", "Stands and Grip", "Power", "Sound and Communication", "Set Utilities", ""], ["Expendables", "Crew", "", "", "", "", "", ""], ["CAMERAS", "", "", "", "", "", "", ""], ["Item", "What's included", "Mount / Type", "Available", "Day rate", "Package saves", "Operator", ""], ["Blackmagic PYXIS 6K Full Kit", "Rods, handles and V-mount plate, 2x 1TB SSD, top monitor, EF / PL / FD adapters, manual follow focus", "L-mount", "2", "₱14,000", "", "", "Full-frame 6K, Blackmagic RAW, 13 stops of dynamic range"], ["Sony FX6 Full Kit", "Rods, handles and V-mount plate, 4x CFexpress cards with reader, 5in top monitor, EF / PL / FD adapters, manual follow focus", "E-mount", "2", "₱14,000", "", "", "Full-frame 4K up to 120fps, built-in variable ND, dual base ISO"], ["LENSES", "", "", "", "", "", "", ""], ["Item", "What's included", "Mount / Type", "Available", "Day rate", "Package saves", "Operator", ""], ["Lens packages", "", "", "", "", "", "", ""], ["DZOFilm Arles Prime Set", "6 lenses: 18, 25, 35, 50, 75, 100mm T1.4", "PL", "1", "₱16,000", "", "", "Full-frame cine primes, matched T1.4 set"], ["DZOFilm Arles Zoom Set", "2 lenses: 25-75mm and 65-180mm T2.6", "PL", "1", "₱12,000", "", "", "Full-frame cine zooms, constant T2.6"], ["DZOFilm Arcana Anamorphic Set", "3 lenses: 32, 45, 75mm T2.1", "PL", "1", "₱10,000", "", "", "1.5x anamorphic cine primes"], ["NISI Athena Prime Set", "5 lenses: 14mm T2.4, 25, 35, 50, 85mm T1.9, plus 2 PL-to-E adapters", "PL", "1", "₱8,000", "", "", "Full-frame cine primes, compact and light"], ["DZOFilm Vespid Prime Set", "6 lenses: 25, 35, 50, 75, 100, 125mm T2.1, plus 2 EF-to-E adapters", "EF", "1", "₱7,000", "", "", "Full-frame cine primes, matched T2.1 set"], ["Sigma Art Prime Set", "6 lenses: 20, 24, 35, 50, 85mm f/1.4 and 135mm f/1.8, plus 2 MC-11 adapters", "EF", "1", "₱8,000", "", "", "Full-frame fast primes, autofocus with MC-11"], ["Sigma Art Zoom Set", "3 lenses: 14-24mm, 24-70mm, 70-200mm f/2.8, plus 2 MC-11 adapters", "EF", "1", "₱7,000", "", "", "Full-frame f/2.8 zooms, autofocus with MC-11"], ["Canon New FD Prime Set", "12 lenses: 15, 17, 20, 24, 28, 35, 50, 85, 100, 100 macro, 135, 200mm", "FD", "1", "₱7,000", "", "", "Vintage Canon FD glass for a softer, classic look"], ["Canon FD SSC Legacy Prime Set", "6 lenses: 20, 28, 35 (concave), 50, 85, 100mm", "FD", "1", "₱7,000", "", "", "Vintage Canon FD SSC glass for a softer, classic look"], ["Canon New FD Zoom Set", "4 lenses: 20-35mm, 28-50mm, 35-105mm f/3.5 and 70-210mm f/4", "FD", "1", "₱3,500", "", "", "Vintage Canon FD zooms"], ["Single lenses", "", "", "", "", "", "", ""], ["Samyang 12mm f/2.8 Fisheye", "", "EF", "1", "₱2,000", "", "", "Full-frame fisheye, 180° view"], ["Lomography Petzval 55mm f/1.7", "Sony FX6 only", "E", "1", "₱2,000", "", "", "Swirly bokeh with adjustable bokeh control ring"], ["Helios Lens", "", "EF", "1", "₱1,500", "", "", "Vintage Soviet lens, swirly bokeh"], ["Sigma Art 14-24mm f/2.8", "", "EF", "1", "₱3,500", "", "", "Full-frame f/2.8 zoom, needs a Sigma MC-11 adapter for FX6"], ["Sigma Art 24-70mm f/2.8", "", "EF", "1", "₱3,500", "", "", "Full-frame f/2.8 zoom, needs a Sigma MC-11 adapter for FX6"], ["Sigma Art 70-200mm f/2.8", "", "EF", "1", "₱3,500", "", "", "Full-frame f/2.8 zoom, needs a Sigma MC-11 adapter for FX6"], ["Sigma Art 20mm f/1.4", "", "EF", "1", "₱2,500", "", "", "Full-frame f/1.4 prime, needs a Sigma MC-11 adapter for FX6"], ["Sigma Art 24mm f/1.4", "", "EF", "1", "₱2,500", "", "", "Full-frame f/1.4 prime, needs a Sigma MC-11 adapter for FX6"], ["Sigma Art 35mm f/1.4", "", "EF", "1", "₱2,500", "", "", "Full-frame f/1.4 prime, needs a Sigma MC-11 adapter for FX6"], ["Sigma Art 50mm f/1.4", "", "EF", "1", "₱2,500", "", "", "Full-frame f/1.4 prime, needs a Sigma MC-11 adapter for FX6"], ["Sigma Art 85mm f/1.4", "", "EF", "1", "₱2,500", "", "", "Full-frame f/1.4 prime, needs a Sigma MC-11 adapter for FX6"], ["Sigma Art 135mm f/1.8", "", "EF", "1", "₱2,500", "", "", "Full-frame f/1.8 prime, needs a Sigma MC-11 adapter for FX6"], ["LENS ADAPTERS", "", "", "", "", "", "", ""], ["Item", "What's included", "Mount / Type", "Available", "Day rate", "Package saves", "Operator", ""], ["NISI E to PL Adapter", "", "PL lens on FX6", "2", "₱250", "", "", ""], ["Sigma MC-11 E to EF Adapter", "Keeps autofocus", "EF lens on FX6", "3", "₱500", "", "", ""], ["K&F E to EF Adapter", "", "EF lens on FX6", "2", "₱100", "", "", ""], ["K&F E to FD Adapter", "", "FD lens on FX6", "4", "₱100", "", "", ""], ["Viltrox L to PL Adapter", "", "PL lens on Pyxis", "2", "₱500", "", "", ""], ["Viltrox L to EF Adapter", "", "EF lens on Pyxis", "2", "₱500", "", "", ""], ["K&F L to EF Adapter", "", "EF lens on Pyxis", "3", "₱100", "", "", ""], ["K&F L to FD Adapter", "", "FD lens on Pyxis", "2", "₱100", "", "", ""], ["FOCUS, MATTEBOXES AND FILTERS", "", "", "", "", "", "", ""], ["Item", "What's included", "Mount / Type", "Available", "Day rate", "Package saves", "Operator", ""], ["Wireless follow focus", "", "", "", "", "", "", ""], ["Tilta Nucleus M II", "Hand wheel, focus motor, 2 spare batteries", "", "1", "₱4,000", "", "", ""], ["Tilta Nucleus M", "Hand wheel, focus motor, 2 spare batteries", "", "1", "₱3,000", "", "", ""], ["Tilta Nucleus Nano II", "Hand wheel, focus motor, metal grip", "", "2", "₱2,000", "", "", ""], ["Matteboxes", "", "", "", "", "", "", ""], ["Tilta Mirage Mattebox Full Kit", "Ring adapters 67 / 72 / 77 / 82mm, rod mount, variable ND, polarizer, double filter tray", "", "2", "₱2,000", "", "", ""], ["Tilta Mirage Mattebox Base Kit", "Ring adapters 67 / 72 / 77 / 82mm, rod mount, double filter tray", "", "2", "₱1,000", "", "", ""], ["Neewer Basic Mattebox", "Ring adapters 67 / 72 / 77 / 82mm, rod mount", "", "2", "₱500", "", "", ""], ["Mattebox filters (95mm, for Tilta Mirage)", "", "", "", "", "", "", ""], ["Neewer 4x5.65 ND Filter Kit", "ND 0.3, 0.6, 0.9, 1.2", "4x5.65", "2", "₱1,500", "", "", ""], ["Vaxis Black Mist Set", "1/8, 1/4, 1/2", "95mm", "2", "₱1,500", "", "", ""], ["Vaxis Pearlaura \"Glimmer\" Set", "1/8, 1/4, 1/2", "95mm", "2", "₱1,500", "", "", ""], ["Vaxis Pure Mist Set", "1/8, 1/4, 1/2", "95mm", "1", "₱1,500", "", "", ""], ["Vaxis IRND Set", "0.3, 0.6, 0.9, 1.2", "95mm", "1", "₱1,500", "", "", ""], ["Vaxis V-Streak, Orange", "", "95mm", "2", "₱1,500", "", "", ""], ["Vaxis V-Streak, Blue", "", "95mm", "2", "₱1,500", "", "", ""], ["Screw-in filters (82mm)", "", "", "", "", "", "", ""], ["Black Mist Diffusion Set", "1/8, 1/4, 1/2", "82mm", "2", "₱1,500", "", "", ""], ["Close-up Diopter Set", "+1, +2, +4, +8", "82mm", "2", "₱1,500", "", "", ""], ["Vaxis VND-CPL Red", "0.3 to 1.5 stops", "82mm", "2", "₱1,500", "", "", ""], ["\"Glimmer\" Shimmer 1/1", "", "82mm", "2", "₱1,500", "", "", ""], ["Handheld effect filters", "", "", "", "", "", "", ""], ["Effects Kit", "Linear, swirl, hazy, kaleidoscope", "80mm", "1", "₱1,500", "", "", ""], ["Prism Set", "3, 6 and 9 sides, 2-in-1", "80mm", "1", "₱1,500", "", "", ""], ["Diopter Set", "+1, +2", "80mm", "1", "₱1,500", "", "", ""], ["Split Diopter Set", "+1, +2, +3", "80mm", "1", "₱1,500", "", "", ""], ["Ghost Filter Set", "2-side and 3-side", "100mm", "1", "₱3,000", "", "", ""], ["Speed Stretch", "", "100mm", "1", "₱1,500", "", "", ""], ["Split Diopter", "", "150mm", "1", "₱1,500", "", "", ""], ["Split Kaleidoscope", "", "150mm", "1", "₱1,500", "", "", ""], ["CAMERA SUPPORT", "", "", "", "", "", "", ""], ["Item", "What's included", "Mount / Type", "Available", "Day rate", "Package saves", "Operator", ""], ["Tripods", "", "", "", "", "", "", ""], ["Sachtler Video 20P Tripod", "100mm bowl head, carbon legs", "", "1", "₱3,000", "", "", ""], ["Sachtler Video 18SB Tripod", "100mm bowl head, standard legs", "", "1", "₱2,500", "", "", ""], ["Sachtler Ace XL II Tripod", "75mm bowl head, standard legs", "", "2", "₱1,500", "", "", ""], ["Sachtler Ace M Tripod", "75mm bowl head, standard legs", "", "2", "₱1,200", "", "", ""], ["Benro BV8 Tripod", "75mm bowl head, standard legs", "", "2", "₱1,200", "", "", ""], ["Baby Tripod (100mm bowl)", "", "", "2", "₱500", "", "", ""], ["Baby Tripod (75mm bowl)", "", "", "2", "₱500", "", "", ""], ["Hi-hat (75 / 100mm bowl)", "", "", "4", "₱500", "", "", ""], ["Dollies and jib", "", "", "", "", "", "", ""], ["Movmax \"Dana\" Dolly", "75mm bowl riser, 3 / 6 / 9ft rails, 2 lowboy stands", "", "1", "₱5,000", "", "", ""], ["Doorway Dolly", "Locally fabricated. Rubber wheels, centipede brace. 5ft straight and curved rails on request", "", "1", "₱6,000", "", "Doorway Dolly Operator", "Locally fabricated in the Philippines, smooth dolly moves through tight doorways"], ["Jimmy Jib 8ft", "Wheel base, counterweights, tripod head", "", "1", "₱10,000", "", "Jib Operator", ""], ["Jimmy Jib 8ft Ronin Package", "Jib with Ronin RS4 Pro, Movmax remote controller, wireless video transmitter and stand", "", "1", "₱15,000", "Save ₱3,100", "Jib Operator", ""], ["Handheld", "", "", "", "", "", "", ""], ["Cine Saddle Bag", "", "", "2", "₱1,500", "", "", ""], ["Tilta Lightweight Shoulder Rig", "", "", "1", "₱1,500", "", "", ""], ["SmallRig VCT Shoulder Rig", "", "", "1", "₱1,500", "", "", ""], ["SmallRig Basic Shoulder Rig", "", "", "1", "₱500", "", "", ""], ["GIMBALS AND STABILIZERS", "", "", "", "", "", "", ""], ["Item", "What's included", "Mount / Type", "Available", "Day rate", "Package saves", "Operator", ""], ["Gimbal packages", "", "", "", "", "", "", ""], ["DJI Ronin 2 Full Kit", "4 dual TB50 battery sets, charger, ring grip, Mitchell mount, cables, case, Antigravity vest", "", "1", "₱30,000", "", "Ronin R2 Technician", "3-axis gimbal, payload up to 13.6kg"], ["DJI Ronin RS4 Pro Full Kit", "Counterweights, Tilta Advance ring grip, Easyrig", "", "1", "₱8,000", "Save ₱1,500", "", "3-axis gimbal, payload up to 4.5kg"], ["DJI Ronin RS3 Pro Full Kit", "Counterweights, DFoto ring grip, Thanos SE support", "", "1", "₱5,000", "Save ₱3,000", "", "3-axis gimbal, payload up to 4.5kg"], ["Gimbals and accessories", "", "", "", "", "", "", ""], ["DJI Ronin RS4 Pro", "Counterweights, briefcase handle", "", "1", "₱5,000", "", "", "3-axis gimbal, payload up to 4.5kg"], ["DJI Ronin RS3 Pro", "Counterweights, briefcase handle", "", "1", "₱4,000", "", "", "3-axis gimbal, payload up to 4.5kg"], ["Tilta Advance Ring Grip", "For RS3 Pro and RS4 Pro", "", "1", "₱1,500", "", "", ""], ["DFoto Ronin Ring Grip", "For RS3 Pro and RS4 Pro", "", "1", "₱1,000", "", "", ""], ["Movmax Incontrol Ronin Controller", "", "", "1", "₱1,000", "", "", ""], ["Digitalfoto Thanos SE", "Gimbal support arm", "", "1", "₱3,000", "", "", ""], ["Digitalfoto Easyrig", "Gimbal support vest", "", "1", "₱3,000", "", "", ""], ["VEHICLE RIGS", "", "", "", "", "", "", ""], ["Item", "What's included", "Mount / Type", "Available", "Day rate", "Package saves", "Operator", ""], ["Movmax Mamba Master Car Mount", "4 suction cups (7in), quick-release plates, shock mount", "", "1", "₱5,000", "", "Car Rigger", ""], ["Car Mount Hard Rig System", "2 front and 1 side setup, 6 suction cups", "", "1", "₱8,000", "", "Car Rigger", ""], ["Tilta Hydra Alien Car Mount", "3 suction cups, dovetail plates, Ronin power supply, shock-absorber arm", "", "1", "₱15,000", "", "Car Rigger", ""], ["MotoCrane Radical Camera Car Package", "Ford Raptor camera car, MotoCrane Radical arm, DJI Ronin 2, Sony FX6 or Pyxis 6K, safety equipment", "", "1", "₱170,000", "", "Full crew included", ""], ["VIDEO VILLAGE", "", "", "", "", "", "", ""], ["Playback package", "What's included", "1 camera", "2 cameras", "3 cameras", "4 cameras", "Operator", ""], ["iPad Playback", "iPad monitor, VTR playback and splitter, wireless transmitters. In-camera audio only", "₱8,000", "₱10,000", "₱12,000", "₱14,000", "Video Assist Operator", ""], ["Seetec Playback", "28in client, 16in director and 16in floor monitors, JBL speaker for client, VTR playback and splitter, wireless transmitters. In-camera audio only", "₱18,000", "₱20,000", "₱22,000", "₱24,000", "Video Assist Operator", ""], ["SWIT Playback", "SWIT FM215 HDR client monitor, 2 SWIT K21-C director and floor monitors, JBL speaker for client, VTR playback and splitter, wireless SDI transmitters. In-camera audio only", "₱28,000", "₱30,000", "₱32,000", "₱34,000", "Video Assist Operator", ""], ["Item", "What's included", "Mount / Type", "Available", "Day rate", "Package saves", "Operator", ""], ["Monitors and transmitters", "", "", "", "", "", "", ""], ["Seetec ATEM 28in Case Monitor", "", "", "1", "₱4,000", "", "", ""], ["Seetec ATEM 16in Floor Monitor", "Rolling stand, 2 V-mount batteries", "", "1", "₱3,500", "", "", ""], ["Seetec ATEM 16in Case Monitor", "", "", "1", "₱3,000", "", "", ""], ["Seetec FV 22in Floor Monitor", "", "", "1", "₱3,000", "", "", ""], ["SWIT FM215 HDR Quad Monitor", "Sunhood", "", "1", "₱6,000", "", "", ""], ["SWIT K21-C Production Monitor", "Sunhood", "", "3", "₱4,000", "", "", ""], ["Portkeys PT5II Monitor", "2 HDMI cables, 4 NP-F960 batteries", "", "2", "₱1,000", "", "", ""], ["Viltrox DC X3 SDI Monitor", "2 HDMI cables, 2 NP-F960 batteries", "", "2", "₱1,000", "", "", ""], ["VTR Rack System", "4-camera switcher, HyperDeck recorder, 4-monitor splitter, 4x 30m SDI cables", "", "1", "₱10,000", "", "Video Assist Operator", ""], ["Accsoon CineView HDMI Transmitter", "Cables, magic arm, NP-F960 battery", "", "7", "₱2,000", "", "", ""], ["Accsoon CineView SDI Transmitter", "Cables, magic arm, NP-F960 battery", "", "5", "₱2,500", "", "", ""], ["Desview T12 Teleprompter", "Tripod, iPad", "", "1", "₱3,000", "", "", ""], ["LIGHTING", "", "", "", "", "", "", ""], ["Item", "What's included", "Mount / Type", "Available", "Day rate", "Package saves", "Operator", ""], ["LED fixtures", "", "", "", "", "", "", ""], ["Nanlux 1200B", "", "Bi-color", "2", "₱7,000", "", "", "Bi-color 1200W-class LED, big daylight and tungsten-balanced source"], ["Nanlite 1200C", "", "Full color", "2", "₱7,000", "", "", "Full-color 1200W-class LED, big source with gel-free color control"], ["Nanlite 720C", "", "Full color", "4", "₱5,500", "", "", ""], ["Nanlite 720B", "", "Bi-color", "4", "₱5,000", "", "", ""], ["Nanlite 500C", "", "Full color", "2", "₱4,500", "", "", ""], ["Nanlite 500B", "", "Bi-color", "4", "₱4,000", "", "", "Bi-color LED, 2700-6500K, Bowens mount"], ["Nanlite 300C", "", "Full color", "2", "₱3,500", "", "", ""], ["Nanlite 300B", "", "Bi-color", "2", "₱3,000", "", "", ""], ["Nanlite 120C", "", "Full color", "2", "₱2,500", "", "", ""], ["Nanlite 120B", "", "Bi-color", "4", "₱2,000", "", "", ""], ["Nanlite 60B", "", "Bi-color", "4", "₱1,500", "", "", ""], ["Tubes, panels and practicals", "", "", "", "", "", "", ""], ["Nanlite PavoTube II 6C Kit", "5-tube kit", "Full color", "1", "₱2,000", "", "", ""], ["Nanlite PavoTube 15C (version 1)", "", "Full color", "4", "₱800", "", "", ""], ["Nanlite PavoTube II 15C", "Grid", "Full color", "4", "₱1,200", "", "", "2ft RGB tube, built-in battery"], ["Nanlite PavoTube II 15X", "Grid", "Full color, pixel", "2", "₱1,500", "", "", "2ft pixel-control RGB tube, built-in battery"], ["Nanlite PavoTube II 30C", "Grid", "Full color", "4", "₱2,000", "", "", "4ft RGB tube, built-in battery"], ["Nanlite PavoTube II 30X", "Grid", "Full color, pixel", "1", "₱2,500", "", "", "4ft pixel-control RGB tube, built-in battery"], ["Godox Knowled F600Bi", "Grid", "Bi-color", "2", "₱6,000", "", "", "4x4ft flexible bi-color LED panel"], ["Aputure Amaran F22C", "Grid", "Full color", "2", "₱4,000", "", "", "2x2ft flexible full-color LED mat"], ["Godox FL200R", "Grid", "", "2", "₱3,000", "", "", ""], ["Nanlite PavoSlim 120B", "Grid", "Bi-color", "2", "₱2,500", "", "", ""], ["Nanlite PavoSlim 60B", "Grid", "Bi-color", "2", "₱2,000", "", "", ""], ["Nanlite MixPanel 150", "Grid", "", "2", "₱2,000", "", "", ""], ["Nanlite PavoBulb 10C Kit", "4-bulb kit", "Full color", "1", "₱2,000", "", "", ""], ["Aputure MC Kit", "4-light kit", "", "1", "₱2,000", "", "", ""], ["Weeylite K60", "", "", "4", "₱500", "", "", ""], ["YNLUX 100RGB", "", "Full color", "2", "₱1,000", "", "", ""], ["LIGHT SHAPING", "", "", "", "", "", "", ""], ["Item", "What's included", "Mount / Type", "Available", "Day rate", "Package saves", "Operator", ""], ["Projectors and fresnels", "", "", "", "", "", "", ""], ["Nanlite 25-45mm Spotlight Projector", "", "Bowens mount", "2", "₱1,500", "", "", ""], ["Nanlite 19° Spotlight Projector", "", "Mini Bowens", "1", "₱1,000", "", "", ""], ["Nanlite 36° Spotlight Projector", "", "Mini Bowens", "1", "₱1,000", "", "", ""], ["Nanlux Fresnel", "", "Nanlux NL mount", "2", "₱1,500", "", "", ""], ["Nanlite Fresnel", "", "Bowens mount", "8", "₱500", "", "", ""], ["Nanlite Mini Fresnel", "", "Mini Bowens", "4", "₱300", "", "", ""], ["Softboxes and domes", "", "", "", "", "", "", ""], ["Soft Dome Ball, Small", "", "Bowens mount", "1", "₱500", "", "", ""], ["Soft Dome Ball, Large", "", "Bowens mount", "1", "₱500", "", "", ""], ["Strip Softbox 30x120cm", "Grid", "", "2", "₱400", "", "", ""], ["Parabolic Softbox 60", "Grid", "", "1", "₱400", "", "", ""], ["Parabolic Softbox 70", "Grid", "", "1", "₱400", "", "", ""], ["Parabolic Softbox 90", "Grid", "", "1", "₱400", "", "", ""], ["Parabolic Softbox 120", "Grid", "", "1", "₱500", "", "", ""], ["Parabolic Softbox 150", "Grid", "", "1", "₱500", "", "", ""], ["Nanlite Rapid 90 Parabolic Softbox", "", "", "6", "₱500", "", "", ""], ["Lantern Softbox", "", "", "8", "₱300", "", "", ""], ["Flags, frames and reflectors", "", "", "", "", "", "", ""], ["4x4 Floppy", "", "", "8", "₱500", "", "", ""], ["4x4 Panel with 216 Diffusion", "", "", "8", "₱500", "", "", ""], ["2x3 Blank Panel", "", "", "3", "₱200", "", "", ""], ["2x3 Survival Kit", "Silk, flag, net, double net, wood cucoloris (breakup and blinds)", "", "1", "₱2,500", "", "", ""], ["2x1.5 Survival Kit", "Silk, flag, net, double net", "", "1", "₱2,500", "", "", ""], ["U-shape Reflector", "1m and 1.8m", "", "2", "₱500", "", "", ""], ["6x5 Chroma Backdrop", "Blue and green", "", "1", "₱200", "", "", ""], ["5-in-1 Reflector, 6x5", "Silver, gold, black, white, diffuser", "", "1", "₱200", "", "", ""], ["5-in-1 Reflector, 150x200", "Silver, gold, black, white, diffuser", "", "1", "₱200", "", "", ""], ["5-in-1 Reflector, 80cm", "Silver, gold, black, white, diffuser", "", "1", "₱200", "", "", ""], ["Butterflies and overheads", "", "", "", "", "", "", ""], ["8x8 Butterfly", "Frame with silk", "", "1", "₱1,500", "", "", ""], ["10x10 Butterfly", "Frame with silk", "", "1", "₱1,000", "", "", ""], ["12x12 Butterfly", "Frame with silk", "", "1", "₱3,000", "", "", ""], ["20x20 Butterfly", "Frame with silk", "", "1", "₱4,500", "", "", ""], ["12x12 Tubular Frame", "4 ropes", "", "1", "₱1,000", "", "", ""], ["20x20 Tubular Frame", "4 ropes", "", "1", "₱1,500", "", "", ""], ["12x12 Blackbacking", "", "", "5", "₱800", "", "", ""], ["12x12 Double Net", "", "", "1", "₱800", "", "", ""], ["12x12 Chroma Green", "", "", "1", "₱1,000", "", "", ""], ["12x12 Chroma Blue", "", "", "1", "₱1,000", "", "", ""], ["12x12 Ultrabounce", "", "", "1", "₱1,000", "", "", ""], ["12x12 Silk", "", "", "1", "₱1,000", "", "", ""], ["20x20 Blackbacking", "", "", "5", "₱1,000", "", "", ""], ["20x20 Double Net", "", "", "1", "₱1,200", "", "", ""], ["20x20 Chroma Green", "", "", "1", "₱1,500", "", "", ""], ["20x20 Chroma Blue", "", "", "1", "₱1,500", "", "", ""], ["20x20 Ultrabounce", "", "", "1", "₱1,500", "", "", ""], ["20x20 Silk", "", "", "1", "₱1,500", "", "", ""], ["8x8 Grid Cloth", "", "", "1", "₱1,000", "", "", ""], ["12x12 Grid Cloth", "", "", "1", "₱1,500", "", "", ""], ["STANDS AND GRIP", "", "", "", "", "", "", ""], ["Item", "What's included", "Mount / Type", "Available", "Day rate", "Package saves", "Operator", ""], ["Stands", "", "", "", "", "", "", ""], ["Maxi Stand", "Locally fabricated. 8 counterweights", "", "1", "₱5,000", "", "Maxi Operator", "Locally fabricated in the Philippines, heavy-duty stand for big lights and frames"], ["Wind-up Stand", "", "", "2", "₱1,500", "", "", ""], ["Hi-roller Stand", "", "", "6", "₱1,000", "", "", ""], ["C-stand", "Long arm, 2 grip heads", "", "30", "₱400", "", "", ""], ["Baby C-stand", "Short arm, 2 grip heads", "", "10", "₱400", "", "", ""], ["Combo Stand", "", "", "4", "₱500", "", "", ""], ["Lowboy", "", "", "2", "₱500", "", "", ""], ["Rolling Stand", "", "", "2", "₱500", "", "", ""], ["004 Light Stand", "", "", "10", "₱100", "", "", ""], ["Backdrop Stand", "10ft telescopic boom, 2 C-stands, 4 spring clamps", "", "2", "₱800", "", "", ""], ["Ronin 2 Stand", "Lowboy, Ronin 2 dock", "", "1", "₱1,000", "", "", ""], ["Ronin RS4 / RS3 Stand", "Lowboy, Ronin dock", "", "1", "₱500", "", "", ""], ["Arms and rigging", "", "", "", "", "", "", ""], ["Kupo Menace Arm Rig", "5ft and 10ft speed rail, lollipop grip head", "", "2", "₱2,000", "", "", ""], ["Junior Boom Arm", "Lollipop grip head", "", "2", "₱1,000", "", "", ""], ["Mini Boom Arm", "", "", "4", "₱500", "", "", ""], ["Kupo Kupole Polecat", "Extends 210cm to 370cm", "", "2", "₱500", "", "", ""], ["Matthellini Clamp", "", "", "20", "₱200", "", "", ""], ["Alligator Clamp", "", "", "20", "₱200", "", "", ""], ["Super Clamp", "", "", "10", "₱200", "", "", ""], ["C-clamp 10in", "", "", "5", "₱200", "", "", ""], ["C-clamp 5in", "", "", "5", "₱200", "", "", ""], ["POWER", "", "", "", "", "", "", ""], ["Item", "What's included", "Mount / Type", "Available", "Day rate", "Package saves", "Operator", ""], ["Toyohama 4KVA Generator", "Generator kit, jerry can", "", "1", "₱3,000", "", "Generator Operator", "Silent inverter generator"], ["Toyohama 12KVA Generator", "Generator kit, 2 jerry cans, power box", "", "1", "₱7,000", "", "Generator Operator", "Silent inverter generator"], ["188Wh V-mount Battery", "With charger", "", "10", "₱500", "", "", ""], ["155Wh V-mount Battery", "With charger", "", "5", "₱500", "", "", ""], ["99Wh V-mount Battery", "With charger", "", "5", "₱400", "", "", ""], ["NP-F960 Battery", "With charger", "", "30", "₱100", "", "", ""], ["30m Generator Cable", "Twist-lock, multiphase plug", "", "2", "₱100", "", "", ""], ["Straight Cable Extension", "For production use", "", "20", "₱50", "", "", ""], ["Multiple Extension", "For production use", "", "20", "₱50", "", "", ""], ["15m Extension Reel", "", "", "10", "₱50", "", "", ""], ["15m Extension Cable", "", "", "10", "₱50", "", "", ""], ["25m Extension Cable", "", "", "5", "₱50", "", "", ""], ["Mini Extension Cable", "40cm 4-port extension", "", "10", "₱50", "", "", ""], ["Variable Voltage Controller", "Light bulb dimmer", "", "5", "₱50", "", "", ""], ["SOUND AND COMMUNICATION", "", "", "", "", "", "", ""], ["Item", "What's included", "Mount / Type", "Available", "Day rate", "Package saves", "Operator", ""], ["Sennheiser MKH 416", "Long shotgun mic, foam, fur, XLR cables", "", "1", "₱3,500", "", "", ""], ["Audio-Technica AT875R", "Short shotgun mic, foam, fur, XLR cables", "", "1", "₱2,500", "", "", ""], ["TASCAM Portacapture X8 Recorder", "32-bit float, 64GB microSD, 8 rechargeable AA", "", "1", "₱3,000", "", "", ""], ["Deity TC-1 Timecode", "3-unit kit", "", "1", "₱1,500", "", "", ""], ["Carbon Fiber Boom Pole", "3.5mm / XLR extension cable", "", "2", "₱500", "", "", ""], ["WLN Handheld Radio Set", "10 radios per set. Red, white and black sets available", "", "3", "₱500", "", "", ""], ["Saramonic WiTalk Intercom (5-way)", "5 headsets, 8 batteries", "", "2", "₱3,000", "", "", ""], ["JBL PartyBox 320 PA System", "4 microphones", "", "1", "₱3,500", "", "", ""], ["SET UTILITIES", "", "", "", "", "", "", ""], ["Item", "What's included", "Mount / Type", "Available", "Day rate", "Package saves", "Operator", ""], ["Atmosphere", "", "", "", "", "", "", ""], ["Jojen 1200W Water Haze Machine", "", "", "1", "₱4,000", "", "", ""], ["Jojen 600W Oil Haze Machine", "", "", "1", "₱3,000", "", "", ""], ["1000W Smoke Machine", "", "", "1", "₱2,000", "", "", ""], ["20in Industrial Fan", "", "", "5", "₱300", "", "", ""], ["On set", "", "", "", "", "", "", ""], ["Apple Box Set", "Full, half, quarter", "", "8", "₱300", "", "", ""], ["Silicone T-marker Set", "4 markers", "", "2", "₱500", "", "", ""], ["Clapper", "Whiteboard marker", "", "2", "₱100", "", "", ""], ["Outdoor Umbrella, 80in", "", "", "4", "₱300", "", "", ""], ["Outdoor Umbrella, 60in", "", "", "2", "₱300", "", "", ""], ["Ladders", "16ft foldable, 8ft and 6ft A-frame. Rate is per ladder", "", "3", "₱400", "", "", ""], ["Sandbag", "", "", "70", "₱20", "", "", ""], ["Carts", "", "", "", "", "", "", ""], ["Production Cart, Large (2x4ft)", "", "", "1", "₱1,000", "", "", ""], ["Production Cart, Medium (1.5x3ft)", "", "", "1", "₱1,000", "", "", ""], ["Production Cart, Small (1.5x2ft)", "", "", "1", "₱1,000", "", "", ""], ["Foldable VTR Cart", "", "", "1", "₱500", "", "", ""], ["Push Cart", "", "", "2", "₱100", "", "", ""], ["EXPENDABLES", "", "", "", "", "", "", ""], ["Item", "", "", "", "Per unit", "", "", ""], ["Duct Tape", "", "", "", "₱150", "", "", ""], ["Masking Tape", "", "", "", "₱100", "", "", ""], ["GI Wire #16 Roll", "", "", "", "₱500", "", "", ""], ["Smoke Liquid (Oil)", "", "", "", "₱1,000", "", "", ""], ["Haze Liquid (Oil)", "", "", "", "₱1,200", "", "", ""], ["Haze Liquid (Water)", "", "", "", "₱1,200", "", "", ""], ["Expendables are billed for what is used on the day.", "", "", "", "", "", "", ""], ["CREW", "", "", "", "", "", "", ""], ["Role", "Department", "", "", "Day rate", "", "", ""], ["Camera Technician", "Camera", "", "", "₱2,500", "", "", ""], ["Camera and RS3/4 Ronin Technician", "Camera", "", "", "₱3,000", "", "", ""], ["Ronin R2 Technician", "Camera", "", "", "₱4,500", "", "", ""], ["Ronin R2 Utility", "Camera", "", "", "₱1,800", "", "", ""], ["Clapper / Camera Utility", "Camera", "", "", "₱1,800", "", "", ""], ["DIT / Data Wrangler", "Camera", "", "", "₱4,000", "", "", ""], ["Head Crew (Team of 10+)", "Grip and Lighting", "", "", "₱3,500", "", "", ""], ["Head Crew", "Grip and Lighting", "", "", "₱2,500", "", "", ""], ["Grip / Lighting Technician", "Grip and Lighting", "", "", "₱1,800", "", "", ""], ["Maxi Operator", "Special Rigs", "", "", "₱2,000", "", "", ""], ["Maxi Grip (Utility)", "Special Rigs", "", "", "₱1,800", "", "", ""], ["Doorway Dolly Operator", "Special Rigs", "", "", "₱2,000", "", "", ""], ["Dolly Grip (Utility)", "Special Rigs", "", "", "₱1,800", "", "", ""], ["Jib Operator", "Special Rigs", "", "", "₱2,000", "", "", ""], ["Jib Grip (Utility)", "Special Rigs", "", "", "₱1,800", "", "", ""], ["Car Rigger", "Special Rigs", "", "", "₱6,000", "", "", ""], ["Car Rig Grip (Utility)", "Special Rigs", "", "", "₱2,000", "", "", ""], ["Video Assist Operator (with system)", "Video Assist", "", "", "₱4,000", "", "", ""], ["Video Assist Operator (patch only)", "Video Assist", "", "", "₱2,500", "", "", ""], ["Video Assist Assistant", "Video Assist", "", "", "₱1,800", "", "", ""], ["Generator Operator / Power Lead", "Power", "", "", "₱2,500", "", "", ""], ["Generator Operator Assistant", "Power", "", "", "₱1,800", "", "", ""], ["Cableman", "Power", "", "", "₱1,800", "", "", ""], ["Best boy", "General", "", "", "₱1,800", "", "", ""], ["Camera Department Utility", "General", "", "", "₱1,800", "", "", ""], ["Caretaker", "General", "", "", "₱2,000", "", "", ""], ["Scaffolding Personnel", "Scaffolding", "", "", "₱1,800", "", "", ""], ["A crew day is 14 hours from call time to wrap, in line with the Eddie Garcia Law. Overtime is ₱200 per hour, billed per started hour.", "", "", "", "", "", "", ""], ["Crew rates are fixed flat day rates.", "", "", "", "", "", "", ""], ["Arrowhead Cinepoint Audio Visual Rental  ·  Caloocan City", "", "", "", "", "", "", ""]];
const $=s=>document.querySelector(s);
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const sid=t=>t.toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'');
const nice=t=>t.toLowerCase().replace(/\b\w/g,c=>c.toUpperCase()).replace(/ And /g,' and ');
const peso=n=>'₱'+Math.round(n).toLocaleString('en-US');
const num=s=>{const m=String(s).replace(/,/g,'').match(/\d+(\.\d+)?/);return m?parseFloat(m[0]):0};
const onlyA=r=>r[0]&&!r.slice(1,7).some(Boolean);
const caps=s=>/[A-Z]/.test(s)&&s===s.toUpperCase();
const isHdr=r=>r[0]==='Item'||r[0]==='Role'||r[2]==='1 camera'||r[4]==='Per unit';
function kind(h){if(h[2]==='1 camera')return'matrix';if(h[4]==='Per unit')return'exp';if(h[0]==='Role')return'crew';return'std'}
const COLS={std:[0,1,2,3,4,6],matrix:[0,1,2,3,4,5,6],exp:[0,4],crew:[0,1,4]};
const REN={'Available':'Qty','Mount / Type':'Mount'};

function parse(rows){
  rows=rows.map(r=>{r=(r||[]).slice(0,8);while(r.length<8)r.push('');return r.map(v=>String(v??'').trim())});
  const m={guide:[],ghead:'How to read this list',sections:[],footer:''};
  let i=rows.findIndex(r=>r[0].toUpperCase()==='HOW TO READ THIS LIST');
  if(i>=0){m.ghead=rows[i][0];for(i++;i<rows.length&&onlyA(rows[i])&&!caps(rows[i][0])&&!/^CONTENTS/i.test(rows[i][0]);i++)m.guide.push(rows[i][0])}
  let ci=rows.findIndex(r=>r[0].toUpperCase().startsWith('CONTENTS'));
  let start=ci>=0?ci+1:0;
  let cur=null,blk=null,pkg=false;
  for(let k=start;k<rows.length;k++){
    const r=rows[k];if(!r.some(Boolean))continue;
    if(onlyA(r)&&caps(r[0])){cur={title:r[0],blocks:[],notes:[]};m.sections.push(cur);blk=null;pkg=false;continue}
    if(!cur)continue;
    if(isHdr(r)){blk={hdr:r,kind:kind(r),rows:[]};cur.blocks.push(blk);pkg=false;continue}
    if(onlyA(r)){
      if(/^Arrowhead/.test(r[0])&&k>rows.length-4){m.footer=r[0];continue}
      if(/[.]$/.test(r[0])){cur.notes.push(r[0]);continue}
      if(blk){blk.rows.push({g:r[0]});pkg=/package/i.test(r[0]);continue}
    }
    if(!blk){blk={hdr:['Item',"What's included",'Mount / Type','Available','Day rate','','Operator',''],kind:'std',rows:[]};cur.blocks.push(blk)}
    blk.rows.push({c:r,p:pkg||(blk.kind==='matrix')});
  }
  return m;
}

const ITEMS={};
const store={get(k,d){try{return JSON.parse(localStorage.getItem(k))??d}catch(e){return d}},set(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}};
/* ---------- tech req matcher ----------
   Generated from the Arrowhead Dispatch matcher (matcher.js + matcher-app.js). Do not hand-edit here: change it in Dispatch, then regenerate.
   Pure functions, no network, no stored data. makeMatcher(ITEMS) -> M;  planList(M, lines) -> one result per line. */
// Gear matcher shared with the website's "paste your list" tool (arrowheadcinepoint.github.io, _build/tools_js.txt).
// Pure functions, no network. makeMatcher(ITEMS) where ITEMS = { name: {name,kind,sec,max,opts:[{p}],inc,spec} }.
function makeMatcher(ITEMS) {
/* ---------- paste a tech req (gear list) ---------- */
const STOP=new Set(['x','pcs','pc','pcs.','units','unit','and','with','w','the','a','of','for','pls','please','need','kit','full','set','sets','qty','nos','no','piece','pieces','day','days']);
const toks=s=>String(s).toLowerCase().replace(/[’']/g,'').split(/[^a-z0-9#.]+/).map(t=>t.replace(/^[#.]+|[.]+$/g,'')).filter(Boolean).map(t=>t.length>3&&/ies$/.test(t)?t.slice(0,-3)+'y':(t.length>3&&/[^s]s$/.test(t)?t.slice(0,-1):t));
const compact=s=>String(s).toLowerCase().replace(/[^a-z0-9]/g,'');
let IDX=null,DF={},NIT=1;
const GEN=new Set(['set','kit','full','package','pro','ii','iii','system','base','large','small','medium','with','case','floor']);
function buildIdx(){IDX=Object.values(ITEMS).filter(it=>it.kind!=='crew').map(it=>{const tk=toks(it.name);return {n:it.name,tk:new Set(tk),all:tk,cp:compact(it.name),sec:it.sec}});
  DF={};for(const e of IDX)for(const t of e.tk)DF[t]=(DF[t]||0)+1;NIT=IDX.length||1}
const DESC=new Set(['filter','power','cinema','electric','item','needed','required','len','lense','boxe','light','camera','cameras','lens','lenses','light','lights','lighting','led','box','boxes','machine','tape','black','white','rig','equipment','gear','body','unit','bag','board','piece','new','old','standard','basic','small','big','large','mini','pro','professional','wireless','video','audio','sound','portable','heavy','duty','kit','full','set']);
const idf=t=>{const d=DF[t]||0;let w=d?Math.log((NIT+1)/(d+1))+0.4:2.2;if(DESC.has(t))w=Math.min(w,0.9);if(/\d/.test(t)&&/[a-z]/.test(t))w*=1.4;else if(/^[\d.]/.test(t))w*=0.9;if(GEN.has(t))w*=0.3;if(t.length<=1)w*=0.5;return w};
const isWord=t=>t.length>2&&/[a-z]/.test(t)&&!/^\d+(ft|in|inch|mm|cm|m|w|wh|k|kva|pcs?|x)$/.test(t);
function lev1(a,b){if(a===b)return true;if(Math.abs(a.length-b.length)>1)return false;let i=0;while(i<a.length&&i<b.length&&a[i]===b[i])i++;
  if(a.length===b.length)return a.slice(i+1)===b.slice(i+1)||(a[i]===b[i+1]&&a[i+1]===b[i]&&a.slice(i+2)===b.slice(i+2));
  return a.length>b.length?a.slice(i+1)===b.slice(i):b.slice(i+1)===a.slice(i)}
/* how well query token t is covered by item e: 1 exact, <1 partial, 0 none */
function tmatch(t,e){if(e.tk.has(t))return 1;
  const dig=/\d/.test(t);
  if(!dig&&t.length>=4){for(const x of e.tk){if(x.length>=4&&(x.startsWith(t)||t.startsWith(x)))return 0.85}}
  if(t.length>=5&&e.cp.includes(t))return 0.75;
  if(!dig&&t.length>=5){for(const x of e.tk)if(x.length>=5&&!/\d/.test(x)&&lev1(t,x))return 0.8}
  return 0}
function score(line){
  const lt=toks(line).filter(t=>!STOP.has(t));if(!lt.length)return [];
  const lcp=compact(line);
  let Tq=0;for(const t of lt)Tq+=idf(t);
  const out=[];
  for(const e of IDX){let Wq=0,strong=false,pen=0,hits=0;
    for(const t of lt){const m=tmatch(t,e),w=idf(t);
      if(m){Wq+=w*m;hits++;if(w>=2.2||/\d/.test(t))strong=true}
      else if(/\d/.test(t)&&[...e.tk].some(x=>/\d/.test(x)))pen+=0.9}
    if(!hits||!strong)continue;
    let Ti=0,Wi=0;for(const x of e.tk){const w=idf(x);Ti+=w;if(lt.some(t=>tmatch(t,{tk:new Set([x]),cp:x})>=0.75))Wi+=w}
    const qcov=Wq/Tq,icov=Ti?Wi/Ti:0;
    let s=5*qcov+2*icov-pen;
    if(lcp.includes(e.cp)&&e.cp.length>=5)s+=2;
    let miss=0;for(const t of lt)if(!tmatch(t,e)&&!DESC.has(t))miss+=idf(t);const dir=(qcov>=0.99&&s>=4)||(qcov>=0.66&&icov>=0.45&&s>=3.4&&miss<=1.3);
    if(qcov>=0.5&&s>=2.2)out.push({n:e.n,s,dir,q:qcov,i:icov,m:miss})}
  return out.sort((a,b)=>b.s-a.s).slice(0,4)}
function splitLines(txt){
  const out=[];
  for(let l of txt.split(/\n|;|\u2022|\t|\s\+\s/)){l=l.trim();if(!l)continue;let d=0,cur='';
    for(const ch of l){if(ch==='('||ch==='[')d++;if(ch===')'||ch===']')d=Math.max(0,d-1);if(ch===','&&!d){out.push(cur);cur=''}else cur+=ch}out.push(cur)}
  return out.map(l=>l.trim().replace(/^[-*\u2013\u2014]+\s*/,'').replace(/^\d{1,2}[.)]\s+/,'').replace(/\blense(s)?\b/gi,(m,x)=>x?'lenses':'lens').trim()).filter(l=>l&&!/^(gear|crew|camera|cameras|lighting|grip|lights|lens(es)?|sound|expendables|notes?|gear list)\s*:?\s*$/i.test(l)&&!isHead(l))}
const HEADRE=/^(tech(nical)?\s*req(uirement)?s?|tech(nical)?\s*rider|equipments?(\s*list)?|gear(\s*list)?|g\s*&\s*e|g\s*and\s*e|grip\s*(&|and)\s*(electric|lighting)|(camera|lighting|grip|sound|g&e|electrical)\s*(dept|department)\.?|day\s*\d+|d\d+)\s*[:\-\u2013]?\s*$/i;const METAL=/^(date|shoot\s*dates?|call\s*time|wrap\s*time|location|venue|client|project|production|dop|dp|director|gaffer|contact|prepared\s*by|total|subtotal)\s*[:\-\u2013]/i;const isHead=l=>HEADRE.test(l)||METAL.test(l)||/:\s*$/.test(l)||(l===l.toUpperCase()&&!/\d/.test(l)&&l.length<=32&&/CAMERA|LENS|POWER|VIDEO|LIGHT|GRIP|STAND|UTILIT|CONSUMABLE|SOUND|AUDIO|CREW|EXPENDABLE|SUPPORT|ACCESSOR|MISC|VILLAGE|CONTROL|SHAPING|FILTER|GIMBAL|MONITOR|OTHERS?|DEPT|DEPARTMENT|G&E|ELECTRIC|EQUIPMENT|TECH|RIDER|PACKAGE/.test(l));
const WORDN={one:1,two:2,three:3,four:4,five:5,six:6,seven:7,eight:8,nine:9,ten:10,twelve:12,pair:2};
function qtyOf(l){let m;
  if(m=l.match(/^\s*[x×]\s*(\d{1,3})\s+(?=\S)/i))return [+m[1],l.slice(m[0].length)];
  if(m=l.match(/^\s*\(\s*(\d{1,3})\s*\)\s*/))return [+m[1],l.slice(m[0].length)];
  if(m=l.match(/^\s*(\d{1,3})\s*(x|pcs?\.?|units?|sets?\s+of|×)(?![\d.])\s*/i))return [+m[1],l.slice(m[0].length)];
  if(m=l.match(/(^|[\s,(-])(x|×)\s*(\d{1,3})\s*\)?\s*$/i))return [+m[3],l.slice(0,m.index)];
  if(m=l.match(/\s*\(\s*(\d{1,3})\s*(pcs?|x|units?)?\s*\)\s*$/i))return [+m[1],l.slice(0,m.index)];
  if(m=l.match(/[\s,:-]+(qty|quantity)?\s*:?\s*(\d{1,3})\s*(pcs?|units?|sets?)\.?\s*$/i))return [+m[2],l.slice(0,m.index)];
  if(m=l.match(/\s(-|–|:)\s*(\d{1,3})\s*$/))return [+m[2],l.slice(0,m.index)];
  if(m=l.match(/[\s,(]+(qty|quantity)\s*:?\s*(\d{1,3})\s*\)?\s*$/i))return [+m[2],l.slice(0,m.index)];
  if(m=l.match(/^\s*(qty|quantity)\s*:?\s*(\d{1,3})\s+/i))return [+m[2],l.slice(m[0].length)];
  if((m=l.match(/^\s*(\d{1,3})\s+(?!(inch|inches|in|ft|feet|foot|mm|cm|m|k|w|kva|wh|d|b|c|x)\b)(?=[a-z])/i))&&!isModelLead(m[1],l.slice(m[0].length),''))return [+m[1],l.slice(m[0].length)];
  if(m=l.match(/^\s*(a\s+)?(one|two|three|four|five|six|seven|eight|nine|ten|twelve|pair)(\s+of)?\s+/i))return [WORDN[m[2].toLowerCase()],l.slice(m[0].length)];
  return [1,l]}
/* common names on tech riders -> our names */
const ALIAS=[[/\bbaby\s+century(\s+stand)?\b/gi,'baby c-stand'],[/\bcentury(\s+stand)?\b/gi,'c-stand'],[/\bgator\b/gi,'alligator'],[/\bmat+h?el+i?ni\b/gi,'matthellini'],
  [/\bsticks\b/gi,'tripod'],[/\bbaby\s+legs\b/gi,'baby tripod'],[/\bhi[\s-]?hat\b/gi,'hi-hat'],[/\bsand\s?bags?\b/gi,'sandbag'],[/\bapple\s?box(es)?\b/gi,'apple box set'],
  [/\bv[\s-]?lock\b/gi,'v-mount'],[/\bwalkie(\s|-)?talkies?\b/gi,'radio'],[/\bslate\b/gi,'clapper'],[/\bcuc[ao]loris\b|\bcookies?\b/gi,'survival kit'],[/\bgen(set|erator)\b/gi,'generator'],
  [/\bmatte?\s?box(es)?\b/gi,'mattebox'],[/\b(black\s?)?pro[\s-]?mist\b|\bpromist\b/gi,'black mist'],[/\bpolari[sz]ers?\b|\bcpl\b/gi,'vnd cpl'],
  [/\bchimera\b/gi,'softbox'],[/\b(china|chinese)\s?ball\b/gi,'lantern softbox'],[/\bmombo(\s?combo)?\b/gi,'combo stand'],[/\b(gator|alligator)\s+clips?\b/gi,'alligator clamp'],
  [/\bclapper\s?board\b/gi,'clapper'],[/\bsand\s?bag\b/gi,'sandbag'],[/\bbaby\s?c[\s-]?stands?\b/gi,'baby c-stand'],[/\bhi[\s-]?hat\b/gi,'hi-hat'],[/\bfd\b/gi,'fd'],
  [/\bdji\s+(rs\s?[34])\b/gi,'ronin $1 pro'],[/\bsmall\s?hd\b/gi,'smallhd'],[/\bwalkie\b/gi,'radio'],[/\bbooms?\s?pole\b/gi,'boom pole'],[/\bfloppies\b/gi,'floppy'],[/\bcutters?\b/gi,'floppy'],
  [/\bv[\s-]?mounts?\b/gi,'v-mount'],[/\bgold\s?mounts?\b/gi,'v-mount'],[/\bpavo\s?(slim|tube|bulb)\b/gi,'pavo$1'],[/\bnanlite\s?pavo\s/gi,'nanlite pavo'],[/\bdiffusion\s?frames?\b|\bbook\s?light\b/gi,'silk'],[/\bneg(ative)?\s?fill\b/gi,'blackbacking'],
  [/\b(pearl(escent|aura)?|glimmer|shimmer)\b/gi,'glimmer'],[/\b(anamorphic\s?)?(flare|streaks?)\b/gi,'v-streak'],[/\boctabox(es)?\b|\boctas?\b/gi,'parabolic softbox'],
  [/\b(rode|videomic|lavalier|lav|wireless mic|boom mic)\b/gi,'microphone'],[/\b(mask(ing)?|paper|mat(te)?)\s?tape\b/gi,'masking tape'],
  [/\b(genny|gen)\b/gi,'generator'],[/(\d+)\s?kva\b/gi,'$1kva'],[/\bfluid\s?head\b/gi,'sachtler'],[/\b(fluid|juice)\b/gi,'liquid'],[/\b(with|w\/)\s+(an?\s+)?(operators?|crew|technicians?|techs?|drivers?|assistants?)\b/gi,'']];
const norm=s=>ALIAS.reduce((a,[re,to])=>a.replace(re,to),String(s));
/* when we do not carry what the rider asks for: closest things we have, and why */
const ALT=[
 [/boom\s?arm|menace|kupo|junior boom|mini boom/i,['Junior Boom Arm','Mini Boom Arm','Kupo Menace Arm Rig'],'Boom arms we carry'],
 [/smoke|fog/i,['1000W Smoke Machine','Jojen 1200W Water Haze Machine','Jojen 600W Oil Haze Machine'],'Atmosphere we carry'],
 [/recorder|zoom\s?f\d|sound\s?devices|mixer|mix\s?pre|field recorder/i,['TASCAM Portacapture X8 Recorder'],'Field recorder we carry'],
 [/gaff(er)?\s?tape|black\s?tape|spike\s?tape/i,['Duct Tape','Masking Tape'],'Tape we carry'],
 [/tentacle|timecode|time\s?code|lockit|sync\s?box/i,['Deity TC-1 Timecode'],'Timecode sync we carry'],
 [/neg(ative)?\s?fill|black\s?(flag|wrap|backing)|duvetyne|solid/i,['12x12 Blackbacking','4x4 Floppy','20x20 Blackbacking'],'Black negative fill we carry'],
 [/chroma|green\s?screen|blue\s?screen|cyc/i,['6x5 Chroma Backdrop','12x12 Chroma Green','20x20 Chroma Green'],'Chroma backdrops we carry'],
 [/shoulder|handheld rig|cage/i,['Tilta Lightweight Shoulder Rig','SmallRig VCT Shoulder Rig','SmallRig Basic Shoulder Rig'],'Shoulder rigs we carry'],
 [/camera bag|dslr bag|backpack|case\b/i,['Cine Saddle Bag'],'Camera bag we carry'],
 [/\b(fx3|fx30|a7s|a7\s?iv|a7r|fx9|fx5|venice|burano)\b/i,['Sony FX6 Full Kit','Blackmagic PYXIS 6K Full Kit'],'Same Sony look and handling, full-frame with built-in ND'],
 [/\b(alexa|arri|amira|red|komodo|raptor|monstro|ursa|bmpcc|pocket\s?[46]k|c70|c300|c500|r5\s?c|s1h|gh[567]|z\s?cam|kinefinity|cinema camera|camera body)\b/i,['Blackmagic PYXIS 6K Full Kit','Sony FX6 Full Kit'],'Our cinema camera kits, full-frame with RAW or 4K 120'],
 [/anamorphic|\b(atlas|orion|cooke\s?anamorphic|hawk|kowa|blazar|sirui)\b/i,['DZOFilm Arcana Anamorphic Set'],'Our anamorphic set'],
 [/\b(cooke|zeiss|supreme|ultra\s?prime|master\s?prime|signature|leitz|summilux|summicron|xeen|cp\.?[23]|sigma\s?cine|primes?|lens\s?set|vintage)\b/i,['DZOFilm Arles Prime Set','NISI Athena Prime Set','Canon FD SSC Legacy Prime Set'],'Cinema prime sets we carry'],
 [/\b(angenieux|optimo|fujinon|cabrio|premista|zoom\s?lens|zooms?)\b/i,['DZOFilm Arles Zoom Set','Sigma Art Zoom Set'],'Zoom sets we carry'],
 [/mat+e+\s?box/i,['Tilta Mirage Mattebox Full Kit','Neewer Basic Mattebox'],'Takes 4x5.65 filters'],
 [/\b(4x5\.?6|4x5\.65|nd|irnd|pola|polari[sz]er|filters?)\b/i,['Neewer 4x5.65 ND Filter Kit','Vaxis IRND Set','Black Mist Diffusion Set'],'Filter sets we carry'],
 [/follow\s?focus|\bff\b|wcu|preston|wireless focus|lens control|\bfiz\b/i,['Tilta Nucleus M II','Tilta Nucleus Nano II'],'Wireless follow focus'],
 [/overhead monitor|client monitor|director'?s? monitor|\b(smallhd|atomos|flanders|tvlogic|ikan)\b|monitors?\b/i,['Seetec ATEM 28in Case Monitor','SWIT K21-C Production Monitor','Seetec ATEM 16in Floor Monitor'],'Monitors we carry'],
 [/teradek|bolt|hollyland|cine\s?eye|wireless video|video (tx|transmitter)|\btx\b/i,['Accsoon CineView SDI Transmitter','Accsoon CineView HDMI Transmitter'],'Wireless video we carry'],
 [/qtake|video village|vtr|playback/i,['Playback package','VTR Rack System'],'Video village we carry'],
 [/steadicam|easy\s?rig|flowcine|serene/i,['Digitalfoto Easyrig','Digitalfoto Thanos SE'],'Support vests and arms we carry'],
 [/\b(movi|gimbal|ronin|stabili[sz]er)\b/i,['DJI Ronin RS4 Pro Full Kit','DJI Ronin 2 Full Kit'],'Gimbals we carry'],
 [/techno\s?crane|crane|jib/i,['Jimmy Jib 8ft','MotoCrane Radical Camera Car Package'],'Jib and crane options'],
 [/\bsliders?\b/i,['Movmax "Dana" Dolly','Doorway Dolly'],'Closest we have to a slider'],
  [/\bdolly|track|slider\b/i,['Doorway Dolly','Movmax "Dana" Dolly'],'Dollies we carry'],
 [/hostess|hood mount|suction|car (rig|mount)|process trailer/i,['Car Mount Hard Rig System','Tilta Hydra Alien Car Mount','Movmax Mamba Master Car Mount'],'Car rigs we carry'],
 [/\b(skypanel|s60|s30|s360|litemat|kino|vortex|orbiter|creamsource|gemini)\b|panel light|softlight/i,['Godox Knowled F600Bi','Nanlite MixPanel 150','Aputure Amaran F22C'],'Soft panel and big soft sources we carry'],
 [/\b(hmi|m18|m40|m90|joker|arrimax|1200d|ls\s?1200|600d|ls\s?600|storm|cinepar|\d+k\s?(hmi|fresnel)?)/i,['Nanlux 1200B','Nanlite 1200C','Nanlite 720B'],'Our biggest LED punches'],
 [/\b(astera|titan|helios|quasar|tube|tubes|infinibar)\b/i,['Nanlite PavoTube II 30X','Nanlite PavoTube II 30C','Nanlite PavoTube II 15C'],'LED tubes we carry'],
 [/\b(300d|300x|ls\s?300|amaran\s?200|forza|nova|cob|led)\b/i,['Nanlite 300B','Nanlite 300C','Nanlite 500B'],'Mid-size LEDs we carry'],
 [/\b(mc|lume|mini light|pocket light|led cube|pixel)\b/i,['Aputure MC Kit','Weeylite K60'],'Small LEDs we carry'],
 [/\bfresnel\b/i,['Nanlux Fresnel','Nanlite Fresnel'],'Fresnel attachments for our LEDs'],
 [/\b(spotlight|leko|source four|projector|gobo)\b/i,['Nanlite 25-45mm Spotlight Projector','Nanlite 19° Spotlight Projector'],'Projection attachments'],
 [/foam|bead\s?board|bounce board|poly\s?board|\b4x8\b|reflector|bounce/i,['5-in-1 Reflector, 150x200','U-shape Reflector','2x3 Blank Panel'],'Bounce options we carry'],
 [/\b(6x6|8x8|12x12|20x20)\b|butterfly|overhead frame|silk|ultra\s?bounce|grid\s?cloth|solid|neg fill/i,['8x8 Butterfly','12x12 Butterfly','12x12 Ultrabounce'],'Frames and rags we carry'],
 [/flag|floppy|cutter|scrim/i,['4x4 Floppy','2x3 Survival Kit'],'Flags we carry'],
 [/\bv-?mount|battery|batteries|gold\s?mount|block\b/i,['188Wh V-mount Battery','155Wh V-mount Battery'],'Batteries we carry'],
 [/distro|cable|extension|stinger|power (box|distribution)/i,['Straight Cable Extension','15m Extension Reel','25m Extension Cable','30m Generator Cable'],'Power cabling we carry'],
 [/\b(mic|microphone|lav|lavalier|shotgun|recorder|sound devices|zoom f\d|mixer)\b/i,['Sennheiser MKH 416','Audio-Technica AT875R','TASCAM Portacapture X8 Recorder'],'Sound kit we carry'],
 [/\b(radio|comms?|intercom|headset)\b/i,['WLN Handheld Radio Set','Saramonic WiTalk Intercom (5-way)'],'Comms we carry'],
 [/\b(haze|hazer|fog|smoke)\b/i,['Jojen 1200W Water Haze Machine','Jojen 600W Oil Haze Machine','1000W Smoke Machine'],'Atmosphere we carry'],
 [/\b(tent|canopy|umbrella|shade)\b/i,['Outdoor Umbrella, 80in','Outdoor Umbrella, 60in'],'Shade we carry'],
 [/\bcart\b|carts/i,['Production Cart, Large (2x4ft)','Production Cart, Medium (1.5x3ft)'],'Carts we carry'],
 [/\b(stand|stands)\b/i,['C-stand','Combo Stand','Hi-roller Stand'],'Stands we carry'],
 [/\bclamps?\b|grip head|cardellini/i,['Matthellini Clamp','Super Clamp','Alligator Clamp'],'Clamps we carry']];
function altsFor(line,have){const out=[];const seen=new Set(have);
  for(const [re,names,why] of ALT){if(!re.test(line))continue;for(const n of names)if(ITEMS[n]&&!seen.has(n)){seen.add(n);out.push({n,s:0,alt:true,why})}if(out.length>=3)break}
  return out.slice(0,3)}
/* ---------- smarter alternatives: match by what the rider actually needs ---------- */
const LIGHTS=[['Nanlux 1200B',1200,'b'],['Nanlite 1200C',1200,'c'],['Nanlite 720C',720,'c'],['Nanlite 720B',720,'b'],['Nanlite 500C',500,'c'],['Nanlite 500B',500,'b'],['Nanlite 300C',300,'c'],['Nanlite 300B',300,'b'],['Nanlite 120C',120,'c'],['Nanlite 120B',120,'b'],['Nanlite 60B',60,'b']];
const PANELS=[['Godox Knowled F600Bi',600,'b'],['Aputure Amaran F22C',200,'c'],['Godox FL200R',200,'c'],['Nanlite MixPanel 150',150,'c'],['Nanlite PavoSlim 120B',120,'b'],['Nanlite PavoSlim 60B',60,'b']];
const TUBES=[['Nanlite PavoTube II 30X',4,'x'],['Nanlite PavoTube II 30C',4,'c'],['Nanlite PavoTube II 15X',2,'x'],['Nanlite PavoTube II 15C',2,'c'],['Nanlite PavoTube II 6C Kit',1,'c']];
const MONS=[['Portkeys PT5II Monitor',5],['Viltrox DC X3 SDI Monitor',7],['Seetec ATEM 16in Case Monitor',16],['Seetec ATEM 16in Floor Monitor',16],['SWIT K21-C Production Monitor',21],['SWIT FM215 HDR Quad Monitor',21.5],['Seetec FV 22in Floor Monitor',22],['Seetec ATEM 28in Case Monitor',28]];
let WANTQ=1;
function near(list,v,want){
  return list.filter(x=>ITEMS[x[0]]).map(([n,w,c])=>({n,d:Math.abs(Math.log((v||1)/w))+(want&&c&&c!==want&&!(want==='c'&&c==='x')?0.6:0)+(ITEMS[n].max&&WANTQ>ITEMS[n].max?0.5:0)+(want&&c&&c!==want?0.01:0)}))
    .sort((a,b)=>a.d-b.d).slice(0,3).map(x=>x.n)}
const wantColour=l=>/\b(rgb\w*|colou?r|full\s?colou?r)\b|\b\d{2,4}c\b|-c\b|pixel/i.test(l)?'c':(/bi-?colou?r|\b\d{2,4}[bxd]\b|\bbi\b|daylight|tungsten|hmi|joker|m18|m40|\b\d(\.\d)?k\b/i.test(l)?'b':'');
function watts(l){let m;
  if(m=l.match(/(\d{2,4})\s?w(att)?s?\b/i))return +m[1];
  if(m=l.match(/\b(\d{2,4})\s?(d|x|c|b|dii|xs|cs)\b/i))return +m[1];
  if(/\bm(18|40|90)\b|arrimax/i.test(l))return 1200;
  if(m=l.match(/\b(\d+(?:\.\d)?)\s?k\b/i)){const k=+m[1];return /hmi|par|joker|daylight/i.test(l)?Math.min(1200,k*700):Math.min(1200,Math.max(60,k*250))}
  if(/joker/i.test(l))return 720;
  if(/\b(godox|aputure|amaran|nanlite|nanlux|forza|ynlux|weeylite|yongnuo|neewer|viltrox|falcon|lupo|dedolight|ls|sl|fl|vl|sz)\b/i.test(l)&&(m=l.match(/(?:^|[^\d.])(?:[a-z]{1,3})?(\d{2,4})(?!\d)/i)))return +m[1];
  return 0}
const isModel=t=>/[a-z]/.test(t)&&/\d/.test(t)&&!/^\d+(\.\d+)?(ft|in|inch|mm|cm|m|w|wh|k|kva|pcs?|x)$/.test(t)&&!/^\d+(\.\d+)?x\d+(\.\d+)?$/.test(t);
const COMP=/\b(arri|alexa|amira|red|komodo|raptor|venice|burano|fx3|fx30|fx9|a7s?\w*|canon|c70|c300|c500|panasonic|lumix|bmpcc|ursa|cooke|zeiss|leica|leitz|angenieux|fujinon|atlas|hawk|kowa|sirui|teradek|hollyland|preston|cforce|smallhd|atomos|flanders|tvlogic|skypanel|astera|quasar|creamsource|litepanels|kino|hmi|m18|m40|joker|arrimax|steadicam|movi|technocrane|qtake|aputure)\b/i;
function smart(line,q){const l=line.toLowerCase();let m;WANTQ=q||1;
  // cameras
  if(/\b(fx3|fx30|a7\s?s\w*|a7\s?iv|a7\s?r\w*|fx9|venice|burano)\b/.test(l))return {n:['Sony FX6 Full Kit','Blackmagic PYXIS 6K Full Kit'],why:'Same Sony sensor family and colour, full-frame with built-in ND'};
  if(/\b(bmpcc|pocket\s?[46]k|ursa|bmcc)\b/.test(l))return {n:['Blackmagic PYXIS 6K Full Kit','Sony FX6 Full Kit'],why:'Same Blackmagic colour science and BRAW'};
  if(/\b(alexa|arri|amira|red|komodo|raptor|monstro|dragon|helium)\b/.test(l)&&!/\b(skypanel|orbiter|m18|m40|wcu|cforce)\b/.test(l))return {n:['Blackmagic PYXIS 6K Full Kit','Sony FX6 Full Kit'],why:'Closest cinema image we carry: full-frame RAW'};
  if(/\b(c70|c80|c300|c400|c500|r5\s?c|eos|s1h|s5\w*|gh[567]|lumix|z\s?cam|kinefinity|cinema camera|camera body)\b/.test(l))return {n:['Sony FX6 Full Kit','Blackmagic PYXIS 6K Full Kit'],why:'Full-frame cinema bodies we carry'};
  // tubes
  if(/\b(astera|titan|helios|hyperion|quasar|tube|tubes|infinibar|pavotube)\b/.test(l)&&!/helios\s?(lens|44|58)/.test(l)){
    const ft=/titan|hyperion|4\s?ft|120\s?cm/.test(l)?4:/helios|2\s?ft|60\s?cm|infinibar/.test(l)?2:4;
    const px=/titan|helios|hyperion|pixel|\bx\b/.test(l)?'x':'c';
    return {n:near(TUBES,ft,px),why:'LED tubes we carry, closest length first'}}
  // lenses
  if(/anamorphic|\b(atlas|orion|hawk|kowa|blazar|sirui|lomo)\b/.test(l))return {n:['DZOFilm Arcana Anamorphic Set'],why:'Our anamorphic set, PL mount'};
  if(/sigma\s?(cine|art|ff|high\s?speed|\d)|\bsigma\b/.test(l))return {n:/zoom|\d{2,3}\s?-\s?\d{2,3}(mm)?\b/.test(l)?['Sigma Art Zoom Set','Sigma Art Prime Set']:['Sigma Art Prime Set','Sigma Art Zoom Set'],why:'The same Sigma Art glass, EF mount'};
  if(/\b(panchro|baltar|k35|cooke\s?s[23]|vintage|canon\s?fd|fd\s?(lens|prime|set)|ssc|helios|petzval)\b/.test(l))return {n:['Canon FD SSC Legacy Prime Set','Canon New FD Prime Set','Helios Lens'],why:'Vintage-character glass we carry'};
  if(/\b(leica|leitz|summilux|summicron|elsie|thalia)\b/.test(l))return {n:['Canon FD SSC Legacy Prime Set','DZOFilm Arles Prime Set'],why:'Character primes we carry'};
  if(/\b(angenieux|optimo|fujinon|premista|cabrio|cn-?e|zoom|zooms)\b/.test(l)&&/lens|zoom|\d+-\d+|angenieux|optimo|fujinon|premista|cabrio/.test(l))return {n:['DZOFilm Arles Zoom Set','Sigma Art Zoom Set','Canon New FD Zoom Set'],why:'Zoom sets we carry'};
  if(/\b(cooke|zeiss|supreme|ultra\s?prime|master\s?prime|signature|cp\.?[23]|xeen|tribe7|primes?|lens\s?(set|kit|package)|lenses)\b/.test(l))return {n:['DZOFilm Arles Prime Set','NISI Athena Prime Set','DZOFilm Vespid Prime Set'],why:'Full-frame cinema primes we carry, PL first'};
  // monitors
  if(/monitor|smallhd|atomos|shinobi|ninja|flanders|tvlogic|cine\s?\d{1,2}|\b70[0-9]\b/.test(l)){let s;
    if(m=l.match(/(\d{1,2}(?:\.\d)?)\s?("|”|''|in\b|inch)/))s=+m[1];
    else if(m=l.match(/cine\s?(\d{1,2})\b/))s=+m[1];
    else if(/smallhd|shinobi|ninja|on-?camera|top monitor|camera monitor|onboard|ac monitor/.test(l))s=6;
    else if(/flanders|tvlogic|director|overhead|client|village|agency|big|playback/.test(l))s=24;
    else s=17;
    const pr=/floor/.test(l)?/Floor/:/case|rack/.test(l)?/Case/:null;let ns=near(MONS,s);if(pr)ns=ns.sort((a,b)=>(pr.test(a)?0:1)-(pr.test(b)?0:1));
    return {n:ns,why:s<10?'On-camera monitors we carry, closest size first':'Director and client monitors we carry, closest size first'}}
  // soft panels
  if(/\b(skypanel|s30|s60|s120|s360|litemat|kino|gemini|panel|softlight|nova\s?p\d*)\b/.test(l)&&!/\bpanel\s+with\b|4x4|2x3/.test(l)){
    const w=/s360/.test(l)?1600:/s120/.test(l)?800:/s60/.test(l)?450:/s30/.test(l)?200:(watts(l)||300);
    return {n:near(PANELS,w,wantColour(l)||(/skypanel|gemini/.test(l)?'c':'')),why:'Soft panels we carry, closest output first'}}
  if(/\bfresnel\b/.test(l))return {n:['Nanlux Fresnel','Nanlite Fresnel','Nanlite Mini Fresnel'],why:'Fresnel attachments for our LEDs'};
  // point-source lights by output
  if(/\b(kva|generator|battery|batteries|cable|cables|tape|stand|stands|clamp|clamps|tripod|dolly|fan|haze|smoke|liquid|marker|apple|sandbag|boom|teradek|bolt|tx|rx|transmitter|receiver|wireless|hollyland|cinelink|monitor|steadicam|zephyr)\b/.test(l))return null;
  if(/\b(hmi|m18|m40|m90|joker|arrimax|tungsten|blonde|redhead|par|cob|aputure|amaran|godox|nanlite|ynlux|weeylite|yongnuo|ls\s?\d+|sl\s?\d+|forza|storm|creamsource|vortex|orbiter|light|lights|led|lamp)\b|\b\d{2,4}\s?(d|x|c|b)\b|\b\d(\.\d)?k\b/.test(l)){
    const w=watts(l);if(w)return {n:near(LIGHTS,w,wantColour(l)),why:`Closest output we carry to about ${w>=1000?(w/1000).toFixed(1).replace('.0','')+'k':w}W`}}
  // wireless video and focus
  if(/teradek|bolt|hollyland|mars\s?\d|cine\s?eye|wireless video|video (tx|transmitter|link)/.test(l))
    return {n:/hdmi|mars|cine\s?eye/.test(l)?['Accsoon CineView HDMI Transmitter','Accsoon CineView SDI Transmitter']:['Accsoon CineView SDI Transmitter','Accsoon CineView HDMI Transmitter'],why:'Wireless video we carry'};
  if(/follow\s?focus|\bff\b|wcu|preston|cforce|lens control|\bfiz\b|nucleus/.test(l))
    return {n:/nano|mini|small|gimbal|light/.test(l)?['Tilta Nucleus Nano II','Tilta Nucleus M II']:['Tilta Nucleus M II','Tilta Nucleus M','Tilta Nucleus Nano II'],why:'Wireless follow focus we carry'};
  return null}
function expandLine(rest){const m=rest.match(/^(.*?)\(([^)]*)\)(.*)$/);if(!m)return null;
  const parts=m[2].split(/\s*(?:,|&|\/|\band\b|\bor\b)\s*/i).map(s=>s.trim()).filter(Boolean);
  if(parts.length<2||parts.length>6||parts.some(p=>p.split(/\s+/).length>3))return null;
  const base=(m[1]+' '+m[3]).replace(/\b(set\s?ups?|setup|sets?|assorted|mixed|mix|w\/)\b/gi,' ').replace(/\s+/g,' ').trim();
  if(!base)return null;
  const tops=parts.map(p=>{const c=score(norm(p+' '+base));return c.length&&c[0].dir?c[0].n:null});
  if(new Set(tops.filter(Boolean)).size<2)return null;
  return parts.map(p=>p+' '+base)}
const SZ=/\b(\d{1,2})\s?x\s?(\d{1,2})\b/i;
function sizeAlt(rest){const m=rest.match(SZ);if(!m)return null;const A=+m[1]*+m[2];
  const rt=toks(rest.replace(SZ,' ')).filter(t=>!STOP.has(t)&&!/^\d+x\d+$/.test(t));if(!rt.length)return null;
  const hit=IDX.filter(e=>/^\d+x\d+/.test(e.n)&&rt.every(t=>tmatch(t,e)>=0.75)).map(e=>{const z=e.n.match(SZ);return {n:e.n,d:Math.abs(Math.log(A/(+z[1]*+z[2])))}}).sort((a,b)=>a.d-b.d);
  if(!hit.length)return null;
  return {n:hit.slice(0,3).map(x=>x.n),why:"We carry this in "+hit.slice(0,3).map(x=>x.n.match(SZ)[0]).join(', ')+" , closest size first"}}
const CREWRE=/\b(dit|data\s?wrangler|wrangler|operator|technician|loader|best\s?boy|cableman|rigger|caretaker|gaffer|key\s?grip|dolly\s?grip|focus\s?puller|1st\s?ac|2nd\s?ac|\bac\b|camera\s?assistant|utility)\b/i;
function rowFor(raw,q,rest){
  const c=score(norm(rest));
  const dirs=c.filter(x=>x.dir);
  if(dirs.length){
    const amb=dirs.length>1&&dirs[0].s-dirs[1].s<0.3&&dirs[0].q<0.999;
    const tie=dirs.length>1&&dirs[0].s-dirs[1].s<0.05;
    if(!(amb||tie))return {raw,q,c,pick:0};
    return {raw,q,c,pick:-1,amb:true}}
  const nr=norm(rest),wk0=c.filter(x=>x.q>=0.6&&x.s>=3&&x.m<=1.3&&x.i>=0.3),have=wk0.map(x=>x.n),sm=smart(nr,q)||sizeAlt(nr);
  const specific=COMP.test(rest)||toks(rest).some(isModel);
  let alts=sm?sm.n.filter(n=>ITEMS[n]).map(n=>({n,s:0,alt:true,why:sm.why})):[];
  if(!alts.length&&!sm)alts=altsFor(nr,have);
  if(!alts.length&&!c.length&&CREWRE.test(rest))return {raw,q,c:[],pick:-1,crew:true};
  let pick=-1;
  if(alts.length){const all=sm?alts.concat(wk0.filter(x=>!alts.some(a=>a.n===x.n))):wk0.concat(alts);if(!specific){all.forEach(a=>{if(a.alt)a.fit=true});pick=0}return {raw,q,c:all,pick}}
  return {raw,q,c,pick}}
const JUNK=[/^(hi(?![\s-]*(hats?|rollers?|boy)\b)\b|hello|hey|dear|good\s(morning|afternoon|evening)|thanks?|thank you|regards|cheers|salamat|po\b)/i,/\b(need the following|following (gear|items)|see (below|attached)|as per|kindly|please (confirm|send|advise|quote)|pls (confirm|send)|availab|quotation|how much|total)\b/i,
  /https?:|www\.|@[a-z0-9-]+\./i,/\+?\d[\d\s()-]{8,}\d/,/\b(shoot|call)\s?(date|time|day)\b|\blocation\b|\bvenue\b|\bwrap\b|\b(date|time|client|project|production|director|dp|budget)\s*:/i,
  /\b(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?\s+\d{1,2}\b|\b(0?[1-9]|1[0-2])\/(0?[1-9]|[12]\d|3[01])\/\d{2,4}\b|\b\d{1,2}\s?(am|pm)\b/i,/\b(gear|equipment)\s+(list|needed|requirements?)\b|\btech(nical)?\s+(rider|specs?|requirements?)\b/i];
const isJunk=l=>/^[\d\s.,:\/-]+$/.test(l)||JUNK.some(re=>re.test(l)&&(re.source[0]!=='\\'||re.source.indexOf('\\d[\\d')!==0||l.replace(/\D/g,'').length>=9));
const ACC=/\s*[,(\[-]?\s*(?:\bw\/o?(?=\s|$)|\bc\/w\b|\b(?:complete|with|incl\.?|including|plus|together\s+with)\b).*$/i;
const cleanLine=l=>{const c=l.replace(ACC,'').replace(/[()\[\]]+/g,' ').trim();return c.length>=3?c:l};
let PSKIP=0,PSKIPL=[];
function parseRows(txt){
  if(!IDX)buildIdx();const rows=[];PSKIP=0;PSKIPL=[];
  for(const raw of splitLines(txt).slice(0,120)){let [q,rest]=qtyOf(raw);rest=cleanLine(rest);const tr=q===1&&rest.match(/^(.*[a-z)])\s+(\d{1,2})$/i);
    if(tr){const t=score(norm(tr[1]));if(t.length&&t[0].dir&&!/\d/.test(t[0].n)){q=+tr[2];rest=tr[1]}}
    if(isJunk(rest)){const t=score(norm(rest));if(!(t.length&&t[0].dir)){if(!/^[\d\s.,:\/-]+$/.test(rest)){PSKIP++;PSKIPL.push(raw)}continue}}
    const ex=expandLine(rest);
    if(ex)for(const p of ex){const r=rowFor(raw,q,p);r.sub=p;rows.push(r)}
    else rows.push(rowFor(raw,q,rest))}
  return rows}

function computeCrew(cart,mode,away){
  const its=cart.map(x=>({it:ITEMS[x.n],q:x.q,n:x.n})).filter(o=>o.it&&o.it.kind!=='crew'&&o.it.kind!=='exp');
  if(!its.length)return [];
  const has=re=>its.filter(o=>re.test(o.n)).reduce((a,o)=>a+o.q,0);
  const R=[];const put=(n,q,why)=>{if(!ITEMS[n]||q<1)return;const f=R.find(r=>r.n===n);if(f)f.q+=q;else R.push({n,q,why})};
  const moto=has(/MotoCrane/i);
  /* gear that always goes out with its operator */
  if(has(/Ronin 2 Full Kit/i))put('Ronin R2 Technician',1,'The Ronin 2 goes out with its technician');
  if(has(/Hard Rig|Hydra|Mamba/i)){put('Car Rigger',1,'Car mounts are rigged by our car rigger');put('Car Rig Grip (Utility)',has(/Hard Rig|Hydra/i)?2:1,'Helps rig and de-rig the car mount')}
  const pb=has(/Playback$/i),vtr=has(/VTR Rack System/i);
  if(pb||vtr){put('Video Assist Operator (with system)',1,'The playback system goes out with its operator');put('Video Assist Assistant',2,'Two assistants run cables and monitors for the playback system')}
  const maxi=has(/Maxi Stand/i);if(maxi)put('Maxi Operator',maxi,'The Maxi stand goes out with its operator');
  const dd=has(/Doorway Dolly/i);if(dd)put('Doorway Dolly Operator',1,'The doorway dolly goes out with its operator');
  const jib=has(/Jimmy Jib/i);if(jib)put('Jib Operator',1,'The jib goes out with its operator');
  const g12=has(/12KVA/i),g4=has(/4KVA/i);
  if(g12||g4)put('Generator Operator / Power Lead',1,'Generators run with a power lead');
  if(g12)put('Generator Operator Assistant',1,'Cable runs for the 12KVA generator');
  const rest=its.filter(o=>!/MotoCrane/i.test(o.n));
  if(mode==='crew'){
    const cams=has(/PYXIS|FX6/i),rs=has(/RS4 Pro|RS3 Pro/i);
    if(cams){if(rs){put('Camera and RS3/4 Ronin Technician',1,'Runs the camera and the RS gimbal');if(cams>1)put('Camera Technician',cams-1,'One per camera')}else put('Camera Technician',cams,cams>1?'One per camera':'Looks after the camera package')}
    else if(rs)put('Camera and RS3/4 Ronin Technician',1,'Builds and balances the RS gimbal');
    else if(its.some(o=>o.it.sec==='LENSES'))put('Caretaker',1,'Looks after the lenses');
    if(!pb&&!vtr&&has(/Monitor|Transmitter/i))put('Video Assist Operator (patch only)',1,'Patches the monitors and transmitters');
    /* only items in the LIGHTING section count as lights: a 1200W haze machine is not a 1200-class light */
    const wOf=it=>{if(!it||it.sec!=='LIGHTING')return 0;const m=it.name.match(/F(\d{3,4})B?i?\b/)||it.name.match(/\b(\d{3,4})[BCX]?\b/);return m?+m[1]:0};
    const big=its.filter(o=>wOf(o.it)>=600).reduce((a,o)=>a+o.q,0),bigF=has(/(12x12|20x20) (Butterfly|Tubular Frame)/i);
    const mid=its.filter(o=>o.it.sec==='LIGHTING'&&/Nanlite (500|300)|F22C|FL200R|MixPanel/i.test(o.n)).reduce((a,o)=>a+o.q,0);
    const small=its.filter(o=>o.it.sec==='LIGHTING').reduce((a,o)=>a+o.q,0)-big-mid;
    const st=has(/C-stand|Hi-roller|Wind-up|Combo Stand|8x8 Butterfly|10x10 Butterfly/i);
    let g=0,why='';
    if(big||bigF){g=big+bigF>=6?6:big+bigF>=4?5:4;why='Big lighting and grip load (1200-class lights or 12x12/20x20 frames)'}
    else if(mid>=2||st>=4){g=3;why='Medium lighting and grip kit'}
    else if(mid||small>=3||st){g=2;why='Small lighting kit and stands'}
    else if(small){g=1;why='A few small lights'}
    put('Grip / Lighting Technician',g,why);
    if(dd)put('Dolly Grip (Utility)',1,'Pushes and lays track for the dolly');
    if(jib)put('Jib Grip (Utility)',1,'Counterweights and assists the jib');
    {const t=R.reduce((a,r)=>a+r.q,0);if(rest.length&&t>=2){const n=t+1;R.unshift(n>=10?{n:'Head Crew (Team of 10+)',q:1,why:'Leads a crew of 10 or more'}:{n:'Head Crew',q:1,why:'Leads the crew and checks the gear out and back'})}}
  }else if(rest.length){
    const val=rest.reduce((a,o)=>a+((o.it.opts[0]||{}).p||0)*o.q,0),cnt=rest.reduce((a,o)=>a+o.q,0);
    const two=val>=60000||cnt>=25||!!away;
    put('Caretaker',two?2:1,two?(!!away?'Out of town: two caretakers look after the gear':'Large package: two caretakers look after the gear'):'Releases the gear and looks after it on set');
  }
  const ORD=['Head Crew','Camera','Ronin','Video','Grip','Dolly','Jib','Maxi','Car R','Generator','Caretaker'];const oi=n=>{const i=ORD.findIndex(k=>n.startsWith(k));return i<0?99:i};
  return R.filter(r=>ITEMS[r.n]).sort((x,y)=>oi(x.n)-oi(y.n));
}
  return { items: ITEMS, parseRows, computeCrew, skipped: () => PSKIP, skippedLines: () => PSKIPL.slice(), score: l => { if (!IDX) buildIdx(); return score(norm(l)); } };
}

// ITEMS for makeMatcher from app inventory rows ({id,kind,name,cat,qty,rate,variants}); variants become price options
function itemsFromInventory(rows) {
  const ITEMS = {};
  for (const r of rows) {
    if (r.retired_at) continue;
    let v = null; try { v = r.variants ? JSON.parse(r.variants) : null; } catch (e) { }
    const opts = v && v.length ? v.map(x => ({ l: x.label, p: Number(x.rate) || 0 })) : [{ p: Number(r.rate) || 0 }];
    ITEMS[r.name] = { name: r.name, id: r.id, kind: r.kind, sec: String(r.cat || '').toUpperCase(), max: r.kind === 'item' ? (r.qty == null ? 1 : r.qty) : 0, opts, inc: r.inc || '', spec: r.specs || '' };
  }
  return ITEMS;
}

// Reads a pasted client message for the quote builder: gear lines (Exact / Swap / Not sure), quantities,
// dates, project and client. Uses the shared website matcher (matcher.js). No network, no AI.
const normPhrase = s => String(s || '').toLowerCase().replace(/^[\s\-*•·>]*(\(?\s*(x\s*no|no|\d+)\s*\)?\s*(x|pcs?|pc|units?|sets?)?\s+)?/i, '').replace(/[^a-z0-9]+/g, ' ').trim();

// one row from the website matcher -> what the app shows
function shape(r, ITEMS) {
  const top = r.pick >= 0 ? r.c[r.pick] : null;
  const opts = []; for (const c of r.c) if (ITEMS[c.n] && !opts.includes(c.n)) opts.push(c.n);
  if (top) {
    const mark = top.alt || top.fit ? 'swap' : r.amb ? 'unsure' : 'exact';
    return { mark, name: top.n, why: top.why || (mark === 'swap' ? 'Closest item we carry' : ''), options: opts.slice(0, 4) };
  }
  if (r.crew) return { mark: 'crew', name: null, why: 'Looks like a crew request', options: [] };
  return { mark: 'unsure', name: opts[0] || null, why: opts.length ? 'Not sure: pick the right one' : 'Not on our list', options: opts.slice(0, 4) };
}

// app-side additions to the website matcher, scored with tools/match-score.mjs
const whyTheirs = l => /\(removed\)$/.test(l) ? 'Removed on the sheet' : /\(from [^)]*\)$/.test(l) ? 'Another supplier brings this' : 'Marked production / c/o prod';
const SKIP_LINE = /^\s*[-*•·]?\s*\(?\s*(x\s*no|no|none|wala)\s*\)\s*/i;
const PROD_MARK = '\u27e8prod\u27e9 ';   // cellsToLines marks rows the client provides
function prep(text, skipped = [], parts = null) {
  return String(text || '').split(/\r?\n/).filter(l => {
    if (l.startsWith(PROD_MARK)) { skipped.push({ raw: l.slice(PROD_MARK.length).trim(), why: whyTheirs(l.trim()) }); return false; }
    if (SKIP_LINE.test(l)) { skipped.push({ raw: l.trim(), why: 'Marked “no” by the client' }); return false; }
    return true; })
    .map(l => { const seg = l.split(/\s\+\s/); if (seg.length > 1 && parts) seg.slice(1).forEach(s => parts.set(s.trim().toLowerCase(), l.trim())); return l; })
    .map(l => l.replace(/\bhi[\s-]*(high[\s-]*)?roller|\bhigh[\s-]*roller/gi, 'Hi-roller').replace(/\blow[\s-]boy\b|\bturtle\s+stand\b/gi, 'Lowboy').replace(/\bgrid\s?cloth\b/gi, 'Grid Cloth').replace(/\b(wide\s+base\s+)?high\s+high\s+stands?\b/gi, 'Hi-roller Stand').replace(/\b0?04\s+(light\s+)?stands?\b|\bblack\s+stands?\s+0?04\b/gi, '004 Light Stand')).join('\n');
}
// things clients ask for that we answer with something else (Swap)
const EQUIV = [
  [/\b(g\s?master|gm)\b.*\bzoom|\bzoom\b.*\b(g\s?master|gm)\b/i, 'Sigma Art Zoom Set', 'Sony G Master zooms: our Sigma Art zooms'],
  [/\b(b7c|bulb)\b/i, 'Nanlite PavoBulb 10C Kit', 'Our RGB bulbs'],
  [/\binfini\s?bar/i, 'Nanlite PavoTube II 30C', 'Closest tube light we carry'],
  [/\bvaxis\b.*\bblack\s?mist\b/i, 'Vaxis Black Mist Set', ''],
  [/^(?!.*\bvaxis\b).*\b(pro\s?mist|black\s?mist)\b/i, 'Black Mist Diffusion Set', ''],
  [/\bglimmer\s*glass\b|\b1\/[48]\s*glimmer\b/i, 'Vaxis Pearlaura "Glimmer" Set', 'Our Glimmer filter set'],
  [/\bcanon\s+(new\s+)?fd\b.*\b\d{2,3}\s?mm\b/i, 'Canon New FD Prime Set', 'Single FD lenses come from our Canon New FD Prime Set'],
  [/^(?!.*mirage).*\b(variable\s?nd|vnd)\b/i, 'Vaxis VND-CPL Red', 'Our variable ND (VND-CPL)'],
  [/^(?!.*\b(seetec|swit|ipad)\b).*\bplayback\b(?!.*\b(seetec|swit|ipad)\b)/i, 'Seetec Playback', 'Playback package: pick Seetec, SWIT or iPad'],
  [/\bfl[uo]+rescent\b|\btube\s?lights?\b/i, 'Nanlite PavoTube II 15C', 'Our LED tubes'],
  [/\bdiopters?\b(?!.*split)/i, 'Diopter Set', ''],
  [/\bmega\s?boom\b/i, 'Junior Boom Arm', 'Our boom arm'],
  [/\bgobo\b/i, '4x4 Floppy', 'Flags we carry'],
  [/^(?!.*\d\s?x\s?\d)(?!.*\bcutter).*\b(black\s+)?flags?\b/i, '4x4 Floppy', 'Flags we carry'],
  [/\bmirage\b.*\b(vnd|variable\s?nd)\b/i, 'Tilta Mirage Mattebox Full Kit', 'The Mirage Full Kit has the variable ND'],
  [/\b(circular\s+)?polari[sz]er\b|\bcpl\b/i, 'Vaxis VND-CPL Red', 'Our polarizer is the VND-CPL'],
  [/\beasy\s?lift\b/i, 'Wind-up Stand', 'Closest we have: our wind-up stand'],
  [/(^|\s)a[\s-]?clamps?\s*$/i, 'Alligator Clamp', 'A-clamps are our Alligator Clamps'],
  [/\b\d[\s-]?way\s+(distributor|extension|socket)|\bdistributor\b/i, 'Multiple Extension', 'Closest we have: our multi-socket extension'],
  [/\bpower\s?cords?\b/i, 'Straight Cable Extension', 'Power cabling we carry'],
  [/\bbounce\s?boards?\b/i, '5-in-1 Reflector, 150x200', 'Closest we have: our 5-in-1 reflector'],
  [/\b(small|mini)\b.*\breflector|\bpebble\b/i, '5-in-1 Reflector, 80cm', 'Closest we have: our 80cm 5-in-1 reflector'],
  [/\bmolton\b/i, '12x12 Blackbacking', 'Closest we have: our 12x12 black backing'],
  [/\bdiffusion\s+frames?\b/i, '4x4 Panel with 216 Diffusion', 'Closest we have: our 4x4 diffusion frame'],
  [/\bhi[\s-]?light\b/i, '12x12 Grid Cloth', 'Closest we have: our 12x12 grid cloth'],
];
// things we never supply (consumables, client's own): shown as Not sure, left out
const NOT_CARRIED = /\b(wind\s+machines?|magic\s+arms?|light\s+control|dmx|sidus|drone|scaffold\w*|gi\s+pipe|pipe\s+clamp|bungy|bungee|ratchet|furniture\s+clamp|wheels\s+and\s+jack|nauticam|pro\s?foto|profoto|broncolor|elinchrom|pro-?11|scrims?|pipe\s?corner|pipes?|big\s?ben|cee\s?\d+\s?a?|distributor\s+box|red\s+(?:komodo|v-?raptor|raptor|dragon|epic|scarlet|gemini|monstro|helium|ranger|weapon)|komodo|arri\s*(?:alexa|amira|mini)\w*|alexa\s*(?:35|mini|lf|classic|65)?|venice|burano)\b/i;
const NOT_OURS = /\b(styro\w*|depron|cartolina|gels?|tape|black\s?wrap|ropes?|alambre|wire|candy|masking|cinefoil|clips|paper|ct[ob])\b/i;
// sizes written the client's way: "120cm softbox" is our Parabolic Softbox 120
const SIZED = [[/\b(\d{2,3})\s?cm\s+(?:parabolic\s+|para\s+)?softbox|\bsoftbox\s+(\d{2,3})\s?cm\b|\bparabolic\s+(?:softbox\s+)?(\d{2,3})\b/i, m => 'Parabolic Softbox ' + (m[1] || m[2] || m[3])],
  [/^\W*(?:\d+\s*x\s*)?(?:dji\s+)?(?:ronin\s+)?rs\s?([34])\s+pro(?:\s+gimbal)?\s*$/i, m => 'DJI Ronin RS' + m[1] + ' Pro'],
  [/\bronin\s*2\b/i, () => 'DJI Ronin 2 Full Kit'],
  [/\b\d{1,2}\s?(ft|feet)\s+ladder|\bladder\b/i, () => 'Ladders'],
  [/\bmatte\s?box\b/i, () => 'Tilta Mirage Mattebox Full Kit'],
  [/\b(\d{1,2}x\d{1,2})\s+(silk|frame|butterfly)\b/i, (m, it) => it[m[1] + ' ' + (m[2].toLowerCase() === 'silk' ? 'Silk' : 'Butterfly')] ? m[1] + ' ' + (m[2].toLowerCase() === 'silk' ? 'Silk' : 'Butterfly') : m[1] + ' Butterfly'],
  [/\b4x4\s+(frame|panel)\b(?!.*floppy)/i, () => '4x4 Panel with 216 Diffusion']];
const GENERIC = new Set(['set', 'kit', 'full', 'with', 'and', 'the', 'for', 'pro', 'ii', 'stand', 'light', 'lights', 'lens', 'lenses', 'camera', 'cameras', 'package', 'system', 'base', 'type', 'large', 'small', 'medium', 'mount', 'one', 'pcs', 'pc', 'unit', 'units']);
const words = s => String(s || '').toLowerCase().replace(/(\d+)\s?cm\b/g, '$1').replace(/[^a-z0-9]+/g, ' ').trim().split(' ').filter(Boolean).map(w => w.length > 3 && /[a-z]s$/.test(w) && !/ss$/.test(w) ? w.slice(0, -1) : w);
function tokenIndex(M) {
  if (M._tix) return M._tix;
  const items = Object.values(M.items).filter(it => it.kind !== 'crew'), freq = {};
  const ix = items.map(it => { const t = new Set(words(it.name).filter(w => !GENERIC.has(w))); t.forEach(w => freq[w] = (freq[w] || 0) + 1); return { n: it.name, t }; });
  return M._tix = { ix, freq };
}
// an item name word that only one or two items have (vespid, lantern, seetec + playback) settles the match
function byWords(M, line) {
  const { ix, freq } = tokenIndex(M);
  const lw = [...new Set(words(String(line).replace(/\b(for|para|sa)\b.*$/i, '').replace(/\(.*?\)/g, ' ')).filter(w => freq[w] && !GENERIC.has(w)))];
  if (!lw.length || !lw.some(w => freq[w] <= 3)) return null;
  let best = [], bn = 0;
  const wt = w => /^\d+$/.test(w) ? 0.5 : /[a-z]/.test(w) && /\d/.test(w) && !/^\d+x\d+$/.test(w) ? 2 : 1;   // a bare number counts less than a word, a model number (fl200r) more
  for (const e of ix) { const n = lw.filter(w => e.t.has(w)).reduce((a, w) => a + wt(w), 0); if (n > bn) { bn = n; best = [e] } else if (n && n === bn) best.push(e); }
  if (best.length !== 1) return null;
  const e = best[0], rare = lw.filter(w => freq[w] <= 3 && wt(w) >= 1);
  if (!rare.some(w => e.t.has(w))) return null;
  if (bn < 1.5 && !lw.filter(w => wt(w) >= 1).every(w => e.t.has(w))) return null;
  return e.n;
}

function readLine(M, line, learned = {}) {
  const parts = new Map(), rows = M.parseRows(prep(line, [], parts));
  if (!rows.length) return null;
  return rowOut(M, rows[/\s\+\s/.test(line) ? rows.length - 1 : 0], learned, parts);   // "A + B": score the B part
}
function rowOut(M, r, learned, parts) {
  const text = String(r.sub || r.raw || '').trim();
  if (text.replace(/[^a-z]/gi, '').length < 2 && !/\b\d{3,4}[a-z]\b/i.test(text)) return null;   // "+2" split off "Diopter +1, +2"
  const key = normPhrase(r.sub || r.raw);
  const out = { raw: String(r.raw).trim(), q: r.q || 1, key };
  { const m = out.raw.match(/^\s*[-*•·]?\s*([1-9]\d?)\s+(?!(?:ft|feet|foot|inch|inches|in|mm|cm|m|k|w|wh|kg|lbs?)\b)(?=[a-z(]|\d+x\d)/i); if (m && out.q === 1) out.q = +m[1]; }   // "2 C stands", "10 C-stands"

  if (learned[key] && M.items[learned[key]]) return Object.assign(out, { mark: 'exact', name: learned[key], why: 'You matched this before', options: [learned[key]], learned: true });
  if (NOT_CARRIED.test(text.replace(/\(.*?\)/g, ' ').replace(/\b(w\/|with)\b.*$/i, ''))) return Object.assign(out, { mark: 'unsure', name: null, why: 'Not on our list', options: [] });
  if (NOT_OURS.test(text.replace(/\(.*?\)/g, ' ').replace(/\b(w\/|with|for|and)\b.*$/i, ''))) return Object.assign(out, { mark: 'cons', name: null, why: 'Consumable: usually from production. Pick an item if you supply it', options: [] });
  const base = shape(r, M.items);
  const head = text.replace(/\s(w\/|with|\+|&)\s.*$/i, '');   // "Nanlux 500C with Parabolic 90": the light, not the softbox
  for (const [re, f] of SIZED) { const m = head.match(re); if (m && M.items[f(m, M.items)]) { const n = f(m, M.items); return Object.assign(out, { mark: 'exact', name: n, why: '', options: [n].concat(base.options.filter(o => o !== n)).slice(0, 4) }); } }
  if (/\btripod\b/i.test(head) && !/\b(baby|hi-?hat|sachtler|benro|ace|20p|18sb)\b/i.test(head.replace(/\(.*?\)/g, ''))) { const opts = ['Sachtler Video 20P Tripod', 'Sachtler Ace XL II Tripod', 'Sachtler Video 18SB Tripod', 'Sachtler Ace M Tripod'].filter(n => M.items[n]); if (opts.length) return Object.assign(out, { mark: 'unsure', name: opts[0], why: 'Which tripod? Pick one', options: opts }); }
  for (const [re, n, why] of EQUIV) if (re.test(text) && M.items[n] && !(base.mark === 'exact' && base.name === n)) return Object.assign(out, { mark: 'swap', name: n, why: why || 'Closest item we carry', options: [n].concat(base.options.filter(o => o !== n && (!/WiTalk/.test(o) || /witalk|intercom/i.test(text)))).slice(0, 4) });
  const ctx = parts && parts.get(String(r.raw).trim().toLowerCase());
  if ((r.sub && r.sub !== r.raw) || ctx) out.part = true;   // split off a longer line ("…, PROJECTION MOUNT", "Canon New FD Prime Set + Zoom lens")
  if (out.part && base.mark !== 'exact') {
    const rw = new Set(words(ctx || r.raw)); const fit = n => words(n).filter(w => rw.has(w) && !GENERIC.has(w)).length;
    const opts = base.options.slice().sort((a, b) => fit(b) - fit(a));
    return Object.assign(out, { mark: 'unsure', name: opts[0] || null, why: 'Part of a longer line: pick the right item', options: opts });
  }
  if (base.mark === 'swap' && byWords(M, text) === base.name) base.mark = 'exact';   // "mathelini clamps" is our Matthellini Clamp, not a swap
  if (base.mark !== 'exact') { const n = byWords(M, text); if (n) return Object.assign(out, { mark: 'exact', name: n, why: '', options: [n].concat(base.options.filter(o => o !== n)).slice(0, 4) }); }
  return Object.assign(out, base);
}

// ---------- plan: one tech-req line -> every item it needs (main item, add-ons, parts we do not charge twice) ----------
// Every rule below is tagged with where it came from: 'spec' (the owner's written rules) or the list it was learned from
// (J1 to J4, the four real lists). planList(..., {hold:'J3'}) switches off the rules learned ONLY from that job, so tools/match-loo.mjs can
// test each list with rules made from the other lists.
const PLAN_NUM = { one: 1, two: 2, three: 3, four: 4, five: 5, six: 6, seven: 7, eight: 8, nine: 9, ten: 10, twelve: 12 };
const HEADING = /^\W*(camera|cameras|lighting|lights?|grip|g\s*&\s*e|lenses?|filters?|monitoring|accessories|audio|sound|power|electrics?|others?|extras?|support|equipment|gear|and|&|,|\s)+\W*$/i;
const HEADING2 = /^\W*(clamps?|stands?|flags?|flashes|dif|diffusion|consumables?|expendables?|rigs?|misc|miscellaneous|lights?|grip|power|gels?|wireless|systems?|special|specials|equipments?|eqipments?|equipement|generators?|and|&|,|\s)+\W*$/i;   // section titles that are also words for gear: skipped only without a quantity
const BRAND_SKIP = new Set(['set', 'kit', 'full', 'package', 'zoom', 'prime', 'lens', 'lenses', 'light', 'lights', 'wireless', 'video', 'camera', 'the', 'new', 'pro', 'with']);
const MAKERS = new Set('nanlite nanlux aputure amaran godox sony canon blackmagic dzofilm sigma tilta sachtler dji kupo seetec swit accsoon portkeys vaxis nisi smallrig movmax benro viltrox neewer jojen digitalfoto desview saramonic sennheiser rode arri red zeiss cooke angenieux fujinon leica panasonic atomos smallhd teradek hollyland litepanels kinoflo astera quasar deity takstar rycote tascam jbl lanparte feelworld laowa matthews avenger manfrotto easyrig'.split(' '));
const brandsOf = M => M._brands || (M._brands = new Set(Object.values(M.items).map(i => words(i.name)[0]).filter(w => w && /^[a-z]{3,}$/.test(w))));
function mkOut(r, items, mark, why, options, extra) {
  const o = Object.assign({}, r, { items, mark, why: why == null ? r.why : why, options: options || r.options || [] }, extra || {});
  o.name = items.length ? items[0].name : null; return o;
}
const chargedMark = m => m === 'exact' || m === 'swap';
const itemsOf = r => r.name && r.mark !== 'cons' && r.mark !== 'crew' ? [{ name: r.name, q: r.q || 1, role: 'main', charged: chargedMark(r.mark) }] : [];
const have = (M, n) => M.items[n] ? n : null;
const tripKind = t => /\b(standard|full|big|regular)\b/.test(t) ? 'std' : /\bbaby\b/.test(t) ? 'baby' : /\bhi[\s-]?hat|high\s?hat\b/.test(t) ? 'hat' : null;

// names, job titles, dates, contact lines and notes pasted with a tech req are not gear: skipped, and still shown under "Skipped lines"
const TITLES = 'directors?|dir|dop|dp|d\\.o\\.p\\.?|cinematographers?|producers?|line producers?|executive producers?|production managers?|pm|production designers?|art directors?|creative directors?|clients?|agency|writers?|copywriters?|1st ad|2nd ad|assistant directors?|stylists?|editors?|colou?rists?|talents?|account managers?|production coordinators?|location managers?|script supervisors?|hmu|make[\\s-]?up|gaffers?|key grips?|best boys?|focus pullers?|camera operators?|sound mixers?|boom operators?';
const NG_LABEL = new RegExp('^(name|names|client|company|agency|brand|' + TITLES + '|contact|contact person|email|e-?mail|phone|mobile|tel|date|dates|shoot\\s?dates?|shoot\\s?days?|call\\s?time|wrap|location|venue|project|job|title|notes?|remarks?|reminders?|prepared\\s+by|requested\\s+by|from|to|cc|subject|address|cast|prod(uction)?\\s+(house|company))\\s*[:\\-–]', 'i');
const NG_TITLE = new RegExp('^(' + TITLES.replace('|gaffers?|key grips?|best boys?|focus pullers?|camera operators?|sound mixers?|boom operators?', '') + ')$', 'i');
const NG_NAME_TITLE = new RegExp('^[A-Z][\\w.\'’-]+(\\s+[A-Z][\\w.\'’-]+){1,3}\\s*[-–—,|/(]\\s*(' + TITLES + ')\\)?$', 'i');
const NG_MONTH = '(jan|feb|mar|apr|may|jun|jul|aug|sep|sept|oct|nov|dec)[a-z]*\\.?', NG_DAYS = '(mon|tue|tues|wed|thu|thur|thurs|fri|sat|sun)[a-z]*\\.?';
const NG_DATE = new RegExp('^(' + NG_DAYS + '[,\\s]*)?((' + NG_MONTH + '\\s+\\d{1,2}|\\d{1,2}\\s+' + NG_MONTH + ')(\\s*(-|–|to|&|,|and)\\s*\\d{1,2})*(,?\\s*\\d{2,4})?|\\d{1,2}[/.-]\\d{1,2}([/.-]\\d{2,4})?)\\s*$', 'i');
function nonGear(body, qm) {
  const t = body.trim(); if (!t) return null;
  if (NG_LABEL.test(t) && !qm) return 'Name, date or note (not gear)';
  if (!qm && /^\W*(?:max(?:imum)?\s+)?(?:budget|set\s*call|crew\s*call|call\s*time|calltime|wrap(?:\s*time)?|pack\s*-?up|shoot(?:ing)?\s*(?:date|day|time)s?|location|loc|venue|pick\s*-?up|drop\s*-?off|return(?:\s*date)?|deadline|quotation|quote|total|rate|schedule|sched)\b/i.test(t)) return 'Note (not gear)';
  if (/^[\w.+-]+@[\w-]+\.[\w.-]+$/.test(t) || /^(\+?\d[\d\s().-]{8,})$/.test(t)) return 'Contact detail (not gear)';
  if (!qm && NG_DATE.test(t)) return 'Date (not gear)';
  if (!qm && (NG_TITLE.test(t) || NG_NAME_TITLE.test(t))) return 'Name or job title (not gear)';
  if (/^((please|kindly|thanks?|thank you|hello|dear|regards|good (morning|afternoon|evening)|attached|fyi)\b|hi\s*[,!])/i.test(t)) return 'Message text (not gear)';
  if (/^\W*(?:(?:boss|sir|ma'?am|maam|kuya|ate|po)\b[\s,]*)?pa\s+(?:quote|confirm|send|check|reply|update|advise|pls|please)\b/i.test(t) || /\b(?:boss|sir|ma'?am|maam|kuya|ate)\b.*\bpa\s+(?:quote|confirm|send|check|reply|update)\b/i.test(t)) return 'Greeting (not gear)';
  return null;
}
const WVIDEO = /\b(pyro|mars\s?(?:m1|4k|\d{3}\w*)|cosmo|bolt)\b/i;
const TITLE_LINE = /^\W*(?:tech(?:nical)?\s*req(?:uirement)?s?|gear\s*list|equipment\s*list)\b\s*[-–—:|]*\s*(.*)$/i;
const looksLikeName = (M, t) => { const w = t.trim().split(/\s+/); return w.length >= 2 && w.length <= 4 && w.every(x => /^[A-Z][a-z'’.-]+$|^(de|del|dela|van|von|bin)$/.test(x)) && !w.some(x => brandsOf(M).has(x.toLowerCase()) || Object.values(M.items).some(it => words(it.name).includes(x.toLowerCase()))); };

// ---------- learned from 20 real client tech reqs (Dec 2026) ----------
// spellings and short names clients use -> how the rest of the matcher reads them
const TIDY = [
  [/\bblack\s+drapes?\b/gi, 'black backing'],
  [/\b(\d{1,2}\s?x\s?\d{1,2})\s?(?:ft|feet)\b/gi, '$1'], [/\b95\s?mm\s+(?:vaxis\s+)?black\s+mist\b/gi, 'Vaxis Black Mist'], [/\baputure\s+f\s?22c?\b/gi, 'Aputure Amaran F22C'], [/\ba-?\s?clamps?\s+(?:small|medium|large)\b/gi, 'a-clamp'],
  [/[\u201c\u201d\u2033]/g, '"'], [/[\u2018\u2019\u2032]/g, "'"], [/\bsoft\s+box/gi, 'softbox'], [/\sw\s+(?=soft|lantern|fresnel|grid|frame|parabolic|projector)/gi, ' w/ '],
  [/\b(\d{2,4}\s?[bc])\s*\(((?=[^)]*\b(?:fresnel|lantern|dome|projector)\b)[^)]*)\)/gi, '$1 with $2'], [/\bpavotubes?\s*(6|15|30)\s?([cx])\b/gi, 'PavoTube II $1$2'],
  [/\bnanlite\s+lanterns?\b/gi, 'Lantern Softbox'], [/\b25\s?-\s?45(?!\s?mm)\b/g, '25-45mm'], [/\b95\s?mm\s+glimmer\b/gi, 'Vaxis Pearlaura Glimmer'], [/^\W*mc\s?pros?\b/gi, 'Aputure MC'], [/\bautopoles?\b/gi, 'polecat'],
  [/\b(butterfly|silk|backing|bounce)\s+(\d{1,2})\s+x\s+(\d{1,2})\b/gi, '$1 $2x$3'],
  [/\bw\/(?!o\b)(?=[a-z0-9])/gi, 'w/ '], [/\bfren?sn?[ea]l\b/gi, 'fresnel'], [/\(\s*for\s[^)]*\)/gi, ' '], [/\bnfd\b/gi, 'New FD'], [/\bpola\s+filters?\b/gi, 'polarizer'],
  [/\bhalf\s?grid\b/gi, 'grid cloth'], [/\bgator\s+grips?\b/gi, 'alligator clamp'], [/\b(?:mist|fog)\s+machines?\b|\bhazers?\b/gi, 'haze machine'], [/\bgenets?\b/gi, 'generator'],
  [/\bpavo\s*(?:ii\s*)?(6|15|30)\s?([cx])\b/gi, 'PavoTube II $1$2'], [/\bnanluxe\b/gi, 'Nanlux'], [/\b(\d{3,4})bb\b/gi, '$1B'],
  [/\b(?:nanlux|nanlite)?\s*(?:forza\s+)?evoke\s+1200\s?b?\b/gi, 'Nanlux 1200B'], [/\bf200r\b/gi, 'FL200R'], [/\bcrank\s+stands?\b/gi, 'wind-up stand'], [/\b(\d{2,3})\s?w(?=\s+v[\s-]?mount)/gi, '$1Wh'], [/\b150\s?wh\b/gi, '155Wh'],
  [/\bbmpcc\s?(\d)k\b/gi, 'bmpcc $1k'], [/\be-?z\s?rig\b/gi, 'easyrig'], [/\b(baby\s+tripods?)\s*\(\s*fluid\s*head\s*\)/gi, '$1'], [/\b(\d{2,3})\s?cm\s+octa\w*/gi, '$1cm softbox'], [/\blanpartes?\b/gi, 'Lanparte'],
];
const tidy = t => TIDY.reduce((a, [re, to]) => a.replace(re, to), t);
// parts, cables and gadgets that share a word with something we rent ("V-mount charger", "D-Tap cable", "NP-FZ100 batteries")
const NO_ITEM = /\bchargers?\b|\bnp-?\s?fz\s?-?\d{2,3}\w*\s+batter|\b(?:base\s?|v[\s-]?mount\s+|manfrotto\s+|quick\s+release\s+)plates?\b|\bd-?tap\b|\busb-?\s?c?\b|\bstinger\b|\btop\s+handle\b|\blight\s+strips?\b|\beco\s?flow\b|\bpower\s+(?:station|supply)\b|\bpeak\s+battery\b|\bsnorri\b|\btruck\b|\bscaff\w*|\bspider\b|\bstool\b|\btrolley\b|\bsatin\b|\bcamera\s+cage\b|\breceiver\s+kit\b|\brunway\b|\bpup\s+adapt|\bcable\s+mat\b|\bdistro\b|\b\d{2,3}a\s+(?:ext|\d|single|to\b)|\bhard\s+case\b|\bhead(?:phone|set)?s?\s+mdr\b|\bmdr[\s-]?\d+|\bath[\s-]?[a-z]?\d+|\bme\s?-?2\b|\buwp\b|\bg[234]\s*-|\bolm\b|\breflector\s+bowls?\b|\bpower\s+cables?\b.*\bfor\b|\b(?:sd|cf\w*|memory)\s+cards?\b/i;
const HEAD3 = /^\W*(?:camera\s+(?:body|bodies|package)|camera\s+[a-d]\b.*|lighting\s+package|modifiers?|full\s+rig|movement\s+rig|light\s+(?:attachments?|control|gadgets?)|grips?|lens\s+focus|communicat?i?on?s?|communicaion|personnel|category|quantity|items?|days?|lens(?:es)?\s+set\s*\([^)]*\)|project\s+\S+(?:\s+\S+)?|provide\s+as\s+needed|c\/o\s.*|℅\s.*)\W*$/i;
const NOTE_LINE = /^\W*(?:with|preferably|should|make\s+sure|changed?\s+to|my|our|need\s+all|sana|kung|para|just|in\s+case|note)\b/i, ASK_LINE = /^\W*(?:please\s+include|please\s+provide|for\s+both|whatever|extra\s+batteries\s+for|cables?\s+needed)\b/i;
// 60 and 120 W Nanlites have the small (mini Bowens) mount: Adam quotes the Mini Fresnel for them
// the projector that fits a light: Mini Bowens lights (60, 120) take the 36°, Bowens lights (300, 500, 720 …) the 25-45mm (Adam, Dec 23)
const projectorFor = (M, n) => /^Nanlite\x20(60|120)[BC]\b/.test(n) ? (M.items['Nanlite 36° Spotlight Projector'] ? 'Nanlite 36° Spotlight Projector' : null) : /^Nanlite\b/.test(n) && M.items['Nanlite 25-45mm Spotlight Projector'] ? 'Nanlite 25-45mm Spotlight Projector' : null;
const fresnelFor = (M, n) => /^Nanlux/.test(n) ? 'Nanlux Fresnel' : /^Nanlite (60|120)[BC]\b/.test(n) && M.items['Nanlite Mini Fresnel'] ? 'Nanlite Mini Fresnel' : /^Nanlite/.test(n) ? 'Nanlite Fresnel' : null;
function realRules(M, text, base, q0, qm) {
  const it = n => M.items[n], opt = a => a.filter(it), head = text.replace(/\s(?:w\/|with|c\/w)\s.*$/i, ''), un = (why, a) => mkOut(base, [], 'unsure', why, opt(a || []));
  const one = (n, mark, why, a) => it(n) ? mkOut(base, [{ name: n, q: q0, role: 'main', charged: true }], mark, why || '', opt([n].concat(a || []))) : null;
  if (HEAD3.test(text) || !qm && NOTE_LINE.test(text) && !/\d\s?x\s/i.test(text)) return mkOut(base, [], 'skipped', 'Heading or note', []);
  if (ASK_LINE.test(text)) return un('A note from the client: please read it');
  if (NO_ITEM.test(head) && !/^\W*(?:sony|blackmagic|canon|red|arri)\s+(?!np)/i.test(head)) return un(/charger/i.test(head) ? 'Not on our list on its own: chargers go out with our batteries' : 'Not on our list');
  if (/^\W*\d{2,3}\s?mm(?:\s*(?:,\s*)?\d{2,3}\s?mm)*(?:\s*f\s?\/?\s?[\d.]+)?(?:\s+macro)?(?:\s+(?:ef|pl|fd))?\W*$/i.test(text)) return un('A focal length on its own: which lens set?', ['DZOFilm Arles Prime Set', 'NISI Athena Prime Set', 'DZOFilm Vespid Prime Set', 'Canon New FD Prime Set', 'Sigma Art Prime Set']);
  if (/^\W*(?:monitor\s+)?(?:wireless\s+)?(?:transmitters?|tx)\s*(?:\+|&|and|\/)?\s*(?:rec(?:ei|ie)vers?|rx)?\W*$/i.test(text)) return un('Wireless video: Arrowhead will confirm. Closest we have: our Accsoon CineView transmitters', ['Accsoon CineView HDMI Transmitter', 'Accsoon CineView SDI Transmitter']);
  if (/\b(?:aa|aaa)\s+batter/i.test(text)) return mkOut(base, [], 'cons', 'Production item: the client usually brings it. Pick one of ours if you need it from us', []);
  if (/\bnets?\s+4\s?x\s?4\b|\b4\s?x\s?4\s+nets?\b/i.test(text)) return un('We do not list a 4x4 net: our survival kits have nets', ['2x3 Survival Kit', '2x1.5 Survival Kit']);
  if (/\bghost\b/i.test(text)) return one('Ghost Filter Set', 'exact');
  if (/\bc[\s-]?clamps?\b/i.test(head) && /\b(5|6|10|12)\s?(?:"|''|in\b|inch)/i.test(text)) { const z = +text.match(/\b(5|6|10|12)\s?(?:"|''|in\b|inch)/i)[1]; return one(z >= 8 ? 'C-clamp 10in' : 'C-clamp 5in', z === 5 || z === 10 ? 'exact' : 'swap', z === 5 || z === 10 ? '' : 'Closest size we have', [z >= 8 ? 'C-clamp 5in' : 'C-clamp 10in']); }
  if (/\banamorphic\b/i.test(text)) return one('DZOFilm Arcana Anamorphic Set', /arcana|dzo/i.test(text) ? 'exact' : 'swap', /arcana|dzo/i.test(text) ? '' : 'Our anamorphic set, PL mount');
  if (/\bsoftlighter\b/i.test(text)) return un('Pick a softbox', ['Parabolic Softbox 120', 'Parabolic Softbox 90', 'Lantern Softbox']);
  { const w = head.match(/^\W*(\d{2,4})\s?w\b.*\b(?:cob|lights?|leds?|pano)\b/i); if (w) { const pano = /pano/i.test(head), near = Object.keys(M.items).filter(n => M.items[n].sec === 'LIGHTING' && (pano ? /F22C|MixPanel|FL200R/ : /^(Nanlux|Nanlite)\s\d+[BC]$/).test(n)).sort((a, b) => Math.abs((a.match(/\d{2,4}/) || [0])[0] - w[1]) - Math.abs((b.match(/\d{2,4}/) || [0])[0] - w[1])); return un('Which light? Closest to ' + w[1] + 'W', near.slice(0, 4)); } }
  if (/\bstar\s+filters?\b/i.test(text)) return un('We do not list a star filter: Arrowhead will confirm', ['Effects Kit']);
  if (/\bcomm?s?\s?sets?\b|\bcommunication\b.*\b(?:set|system)s?\b|\bwireless\s+headsets?\b/i.test(text)) return un('Radios or headsets?', ['WLN Handheld Radio Set', 'Saramonic WiTalk Intercom (5-way)']);
  if (/\bhand\s?held\s+(?:rig|kit)\b/i.test(text)) return un('Which shoulder rig?', ['SmallRig VCT Shoulder Rig', 'Tilta Lightweight Shoulder Rig', 'SmallRig Basic Shoulder Rig']);
  if (/\bsuper\s?bounce\b/i.test(text) && !/\d\s?x\s?\d/.test(text)) return un('Which size? Our Ultrabounce comes in 12x12 and 20x20', ['12x12 Ultrabounce', '20x20 Ultrabounce']);
  { const z = /\bmonitors?\b/i.test(text) && text.match(/\b([5-7])\s?(?:"|''|in\b|inch)/i); if (z && !/viltrox|portkeys/i.test(text)) return z[1] === '5' ? one('Portkeys PT5II Monitor', 'swap', 'On-camera monitors we carry, closest size first', ['Viltrox DC X3 SDI Monitor']) : one('Viltrox DC X3 SDI Monitor', 'swap', 'On-camera monitors we carry, closest size first', ['Portkeys PT5II Monitor']); }
  if (/^\W*monitors?\s*\(/i.test(text)) return un('Which monitors?', ['Seetec ATEM 16in Floor Monitor', 'SWIT FM215 HDR Quad Monitor', 'Seetec FV 22in Floor Monitor', 'SWIT K21-C Production Monitor']);
  if (/^\W*speakers?\b/i.test(text)) return un('Speaker: is it for playback, or a PA?', ['JBL PartyBox 320 PA System']);
  if (/\bgodox\s+[a-z]{0,2}200/i.test(head) && !/fl200r/i.test(head)) return un('We do not carry that light: our closest is the Godox FL200R', ['Godox FL200R', 'Nanlite MixPanel 150']);
  // a camera with "tripod (standard, baby, hi-hat)": the camera first, then each tripod
  { const c = text.match(/^(.*?)\b(?:with|w\/|and|\+)\s*(?:complete\s+accessories\s*(?:and|&|,)\s*)?(tripods?\s*(?:set\s*(?:up)?)?\s*\([^)]*\b(?:baby|hi[\s-]?hat)\b[^)]*\))/i);
    if (c && c[1].trim()) { const cam = planOne(M, q0 + ' x ' + c[1].trim(), { opt: opt0 || {}, learned: {} }), tri = planOne(M, q0 + ' x ' + c[2], { opt: opt0 || {}, learned: {} });
      if (cam.items.length && cam.items[0].charged && it(cam.items[0].name).sec === 'CAMERAS' && tri.items.length) return mkOut(base, cam.items.concat(tri.items.map(i => Object.assign({}, i, { role: 'addon' }))), 'swap', 'Camera and tripods: ' + tri.items.map(i => i.q + ' ' + i.name).join(', '), cam.options); } }
  if (/^\W*ipads?\b/i.test(text)) return un('iPad: for playback, or for light control?', ['iPad Playback']);
  if (/\b(?:big|long|large)\b.*\bboom\s?arm\b/i.test(head)) return one('Junior Boom Arm', 'swap', 'Our longer boom arm', ['Mini Boom Arm', 'Kupo Menace Arm Rig']);
  if (/\bmaxi\W*\s+menace\b/i.test(text)) return one('Maxi Stand', 'swap', 'Closest we have: our Maxi Stand', ['Kupo Menace Arm Rig']);
  if (/\bevoke\s+2400|\b2400\s?b\b/i.test(head)) return un('We do not carry a 2400W light. Our biggest is the Nanlux 1200B', ['Nanlux 1200B', 'Nanlite 1200C']);
  if (/^\W*(?:dji\s+)?ronin\s*$/i.test(head)) return un('Which Ronin?', ['DJI Ronin RS4 Pro Full Kit', 'DJI Ronin RS3 Pro Full Kit', 'DJI Ronin 2 Full Kit']);
  if (/\b(?:g\s?master|gm)\b/i.test(text) && /\bset\b|zoom|\d{2}\s?-\s?\d{2}/i.test(text)) return one('Sigma Art Zoom Set', 'swap', 'Sony G Master zooms: our Sigma Art zooms');
  if (/\bfd\b/i.test(text) && /\bzoom\b|\d{2}\s?-\s?\d{2,3}\s?mm/i.test(text) && !/prime/i.test(text)) return one('Canon New FD Zoom Set', /new\s+fd/i.test(text) ? 'exact' : 'swap', /new\s+fd/i.test(text) ? '' : 'Our Canon zooms are the New FD set');
  if (/^\W*(?:canon\s+)?(?:ef|pl|fd)\s+(?:locking\s+)?adapt[eo]rs?\W*$/i.test(text)) return un('Which adapter? Our camera kits already come with EF, PL and FD', /\bpl\b/i.test(text) ? ['NISI E to PL Adapter', 'Viltrox L to PL Adapter'] : /\bfd\b/i.test(text) ? ['K&F E to FD Adapter', 'K&F L to FD Adapter'] : ['K&F E to EF Adapter', 'K&F L to EF Adapter', 'Sigma MC-11 E to EF Adapter', 'Viltrox L to EF Adapter']);
  { const t = /\btubes?\b/i.test(text) && !/pavo|nanlite/i.test(text) && text.match(/\b([24])\s?(?:ft|feet|foot)\b/i); if (t) return one(t[1] === '4' ? 'Nanlite PavoTube II 30C' : 'Nanlite PavoTube II 15C', 'swap', 'Our ' + t[1] + 'ft LED tubes', t[1] === '4' ? ['Nanlite PavoTube II 30X'] : ['Nanlite PavoTube II 15X']); }
  if (/\b4\s?x\s?4\s+silks?\b/i.test(text)) return one('4x4 Panel with 216 Diffusion', 'swap', 'Closest we have: our 4x4 diffusion frame');
  if (/\b24\s?x\s?36\b.*\bsilks?\b/i.test(text)) return un('24x36in is 2x3ft: which one?', ['2x3 Blank Panel', '2x3 Survival Kit', '4x4 Panel with 216 Diffusion']);
  { const b = text.match(/\b(\d{1,2})\s?x\s?\1\s+black\s?backing\b/i); if (b && !it(b[1] + 'x' + b[1] + ' Blackbacking')) return un('We do not have ' + b[1] + 'x' + b[1] + ' black backing: pick the closest', +b[1] > 12 ? ['20x20 Blackbacking', '12x12 Blackbacking'] : +b[1] > 8 ? ['12x12 Blackbacking', '20x20 Blackbacking'] : ['8x8 Butterfly', '12x12 Blackbacking']); }
  { const g = text.match(/\b(\d{1,2}x\d{1,2})\s+grid\s?cloth\b/i); if (g && it(g[1].toLowerCase() + ' Grid Cloth')) { const S = g[1].toLowerCase(), o = one(S + ' Grid Cloth', 'exact'); if (/\bframe\b/i.test(text) && it(S + ' Tubular Frame') && !/without|w\/o/i.test(text)) o.items.push({ name: S + ' Tubular Frame', q: q0, role: 'addon', charged: true }); return o; } }
  { const n = text.match(/\b(?:nanlite|forza)\s+(?:forza\s+|fc\s+|fs\s+)?(60|120|300|500|720)\b(?!\s?[a-z])/i); if (n && it('Nanlite ' + n[1] + 'B')) return planOneAgain(M, text.replace(n[0], 'Nanlite ' + n[1] + 'B'), base, q0, it('Nanlite ' + n[1] + 'C') ? 'Bi-color or RGB? We picked the bi-color' : 'Closest we have: our Nanlite ' + n[1] + 'B (bi-color)'); }
  return null;
}
function planOneAgain(M, text, base, q0, why) {
  const o = planOne(M, q0 + ' x ' + text, { opt: opt0 || {}, learned: {} }); o.raw = base.raw; o.key = base.key;
  if (why && o.mark === 'exact') { o.mark = 'swap'; o.why = why; const c = o.items[0].name.replace(/B$/, 'C'); if (M.items[c] && !o.options.includes(c)) o.options.push(c); } return o;
}
// ---------- counts and several items on one line ----------
const COUNT_W = Object.assign({ isa: 1, isang: 1, dalawa: 2, dalawang: 2, tatlo: 3, tatlong: 3, apat: 4, lima: 5, limang: 5, anim: 6, pito: 7, pitong: 7, walo: 8, walong: 8, siyam: 9, sampu: 10, sampung: 10, dosena: 12, dosenang: 12, dozen: 12, onse: 11, 'labing-isa': 11, labingisa: 11, dose: 12, labindalawa: 12, 'labing-dalawa': 12, trese: 13, labintatlo: 13, katorse: 14, 'labing-apat': 14, labingapat: 14, kinse: 15, labinlima: 15, 'labing-lima': 15, disisais: 16, 'labing-anim': 16, labinganim: 16, disisiyete: 17, labimpito: 17, 'labing-pito': 17, disiotso: 18, labingwalo: 18, 'labing-walo': 18, disinuwebe: 19, labinsiyam: 19, 'labing-siyam': 19, bente: 20, beinte: 20, dalawampu: 20, dalawampung: 20, trenta: 30, treinta: 30, tatlumpu: 30, kwarenta: 40, apatnapu: 40, singkwenta: 50, singkuwenta: 50, limampu: 50 }, { one: 1, two: 2, three: 3, four: 4, five: 5, six: 6, seven: 7, eight: 8, nine: 9, ten: 10, twelve: 12 });
const CW = Object.keys(COUNT_W).sort((a, b) => b.length - a.length).join('|');
const C_UNIT = '(?:pcs?|pieces?|pirasong?|piraso|units?|sheets?|bod(?:y|ies)|ea|each)\\.?';
const C_LEAD = new RegExp('^(?:(half\\s+(?:a\\s+)?dozen)|(\\d{1,2})\\s+(?:dozen|dosena)|(?:a\\s+)?(' + CW + '))(?:\\s+(?:na|of))?(?:\\s+' + C_UNIT + ')?\\s+(?=\\S)', 'i');
const C_NA = new RegExp('^(\\d{1,3})\\s+na\\s+(?:piraso(?:ng)?\\s+)?(?=\\S)', 'i');
const C_TAIL = [
  new RegExp('[\\s,(–:=-]+(\\d{1,3})\\s*(?:na\\s+)?' + C_UNIT + '\\s*(?:kit|set)?\\s*\\)?\\s*$', 'i'),   // "- 20 pcs", "6 each", "6 na piraso", "8pcs kit"
  /[\s,(–-]+tig[\s–-]*(\d{1,3})\s*$/i,             // "tig 4": 4 each
  /[\s,(]+(?:x|×)\s*(\d{1,3})\s*\)?\s*$/i,             // "x4", "x 8"
  /\s*\(\s*(\d{1,3})\s*x?\s*\)\s*$/i,                  // "(20)"
  /\s*(?:[:=]|\s[-–])\s*(\d{1,3})\s*$/,                // "sandbag: 20", "c-stands - 10"
];
const C_TAILW = new RegExp('\\s+(?:x\\s*)?(' + CW + ')(?:\\s+' + C_UNIT + ')?\\s*$', 'i');
const C_MID = /^(.*[a-z)].*?)\s+(\d{1,3})\s?pcs?\.?\s+(.+)$/i;                                    // "Amaran 200x 2pcs with lantern"
const C_XMID = /^(.*[a-z0-9])\s+(?:x|×)\s*(\d{1,3})\s+\(?\s*((?:w\/|with)\s*.+?)\)?\s*$/i;   // "500C x 2 (w/ softbox)"
const ACCESSORY = /\b(soft\s?box|spot\s?light|fresnel|lantern|projector|projection|frame|grid|dome|barndoors?|reflector)\b/i;
const ALL_EACH = /[\s,(–-]+(?:tig[\s–-]*(\d{1,3})|(\d{1,3})\s*(?:each|ea)\.?)\s*$/i;
const SECTION = /^\W*(?:camera|cameras|lens|lenses|lights?|lighting|grip|g\s?&\s?e|electrics?|electrical|power|sound|audio|support|monitors?|monitoring|video|gear|equipments?|others?|misc|add|plus|stands?|clamps?)\s*:\s*(?=\S*[a-z0-9])(?!\d+\s*(?:pcs?|units?|x)?\s*$)/i;
const NOT_COUNT = /^\W*(day|date|total|sub-?total|pax|page|budget|time|call\s?time|unit|scene|episode|ep|part|option|phase|week|channels?|iso|fps)\b/i;
// "sandbag: 20", "Tatlong sandbag", "clamp 6 each" -> "20 x sandbag" ... a line that already starts with its count is left alone
let ITEM_TEXT = '';
const BARE_SKIP = /^(day|days|camera|cam|unit|scene|ep|episode|option|part|page|set|phase|week|channel|channels|cam a|cam b|take|shot|no|number|item|rev|revision|v|version|size|type|model|f|t|iso|fps|k|mm|cm|ft|feet|foot|inch|inches|in|w|wh|kg)$/i;
const MONTH_W = /^(jan|feb|mar|apr|may|jun|jul|aug|sep|sept|oct|nov|dec)[a-z]*\.?$/i;
// ---- reading how people really type (website additions: port to Dispatch) ----
let ITEM_NAMES = [];
const GENERIC_KIND = /^(mic|mics|microphone|shotgun|boom|light|lights|led|panel|softbox|lens|lenses|monitor|tripod|gimbal|stand|tube)$/;
// a number that starts a line is a model when it has a leading zero ("004 Light Stand") or when a 3-4 digit number names one of our items ("416 mic")
function isModelLead(n, rest, marker) {
  if (/^0\d/.test(n)) return true;
  if (marker || +n < 100) return false;
  const rw = String(rest).toLowerCase().split(/[^a-z0-9]+/).filter(w => w.length >= 3).map(w => w.replace(/s$/, ''));
  if (!rw.length) return false;
  const re = new RegExp('(?<![\\w.])' + n + '(?![\\w.])');
  for (const nm of ITEM_NAMES) {
    if (!re.test(nm)) continue;
    const nw = nm.split(/[^a-z0-9]+/).map(w => w.replace(/s$/, ''));
    if (rw.some(w => nw.includes(w)) || (rw.length === 1 && GENERIC_KIND.test(rw[0]))) return true;
  }
  return false;
}
const FILL_PRE = /^(?:(?:pls|please|plz|kindly|paki-?\w*|pa-?(?:include|rent|add)|pahiram|paarkila|mag-?rent|hihiram|kailangan|kailangang|need|needs|include|includes?\s*:|also|add|kuha|pakuha|can\s+we\s+(?:get|have)|can\s+i\s+(?:get|have)|we\s+need|i\s+need|we(?:'d|\s+would)\s+like|i(?:'d|\s+would)\s+like|looking\s+for)\b(?:\s+(?:ko|namin|po|kami|ng|na|of|sana|lang|yung|ung|a|an|the|some|ako|ka))*[\s,:;-]*)+/i;
const FILL_SUF = /(?:[\s,.;!:-]+(?:thanks?(?:\s+(?:you|po|a\s+lot|so\s+much))?|thank\s+you(?:\s+(?:po|so\s+much))?|salamat(?:\s+(?:po|ulit))?|maraming\s+salamat(?:\s+po)?|ty|tysm|pls|please|plz|po|opo|lang|naman|din|rin|sana|ha|hehe+))+[\s.!]*$/i;
const RANGE_BAD = /^(?:ft|feet|foot|inch|inches|in|mm|cm|m|k|w|wh|kg|lbs?|day|days|pax|hrs?|hours?|pm|am|jan|feb|mar|apr|may|jun|jul|aug|sep|sept|oct|nov|dec)[a-z]*\b/i;
// polite words around a line, Filipino and English counts, "4-6 c-stands": one clean line for the matcher, plus a note when we had to choose
function fillers(line) {
  const t = String(line);
  if (t.startsWith(PROD_MARK)) return { t, note: '' };
  const lead = (t.match(/^\s*[-*•·–]+\s*/) || [''])[0];
  let b = t.slice(lead.length), note = '';
  const c = b.replace(FILL_PRE, '').replace(FILL_SUF, '').trim();
  if (c && /[a-z0-9]{2}/i.test(c) && (!nonGear(b.trim(), null) || (/\d/.test(c) && !nonGear(c, null)))) b = c;
  b = b.replace(/^(?:isa(?:ng)?|a|one)\s+(?:dosena(?:ng)?|dozen)(?:\s+(?:na|ng|of))?\s+(?=\S)/i, '12 x ').replace(/^kalahating\s+dosena(?:\s+(?:na|ng|of))?\s+(?=\S)/i, '6 x ');
  const m = b.match(/^(\d{1,3})\s*(?:[-–—]|\sto\s)\s*(\d{1,3})\s*(?:x\s*|pcs?\.?\s+|pieces?\s+)?(?=[a-z])/i);
  if (m && +m[1] > 0 && +m[2] > +m[1] && !RANGE_BAD.test(b.slice(m[0].length))) { b = m[2] + ' x ' + b.slice(m[0].length); note = 'Check quantity: you wrote ' + m[1] + ' to ' + m[2] + ', so we used ' + m[2]; }
  return { t: lead + b, note };
}
function bareTailOk(prefix, n, mga) {   // "apple box 3", "sandbag mga 10": a bare count after the name. Not "Nanlite 60", "Sigma 35", "Ronin 2" (model numbers), not a date
  const lw0 = prefix.trim().split(/\s+/).pop().toLowerCase();
  if (/^\d{2,4}[bcdx]$/.test(lw0) && +n <= 99 && !(ITEM_TEXT && new RegExp(lw0 + '[\\s-]*' + n + '(?![.\\d])').test(ITEM_TEXT))) return true;   // "300b 2", "720c 3": a model with its letter, then how many
  const lw = prefix.trim().split(/\s+/).pop().replace(/[^a-z-]/gi, '').toLowerCase();
  if (!/^[a-z][a-z-]{2,}$/.test(lw) || BARE_SKIP.test(lw) || MONTH_W.test(lw)) return false;
  if (mga) return true;
  if (ITEM_TEXT && new RegExp('\\b' + lw.replace(/[^a-z]/g, '') + '[\\s-]*' + n + '(?![.\\d])').test(ITEM_TEXT.replace(/-/g, ''))) return false;
  if (+n >= 10 && ITEM_TEXT && new RegExp('(?<![\\w.])' + n + '(?:mm)?(?![\\w.])').test(ITEM_TEXT)) return false;
  return true;
}
function leadCount(line) {
  const raw = String(line), b = raw.replace(/^\s*[-*•·–]+\s*/, '').trim(); let m;
  if (!b || b.startsWith(PROD_MARK.trim()) || b.includes('|') || NOT_COUNT.test(b) || nonGear(b, null)) return raw;
  if ((m = b.match(/^(\d{1,2})?\s*pairs?\s+(?:of\s+)?(?=\S)/i))) return 2 * (m[1] || 1) + ' x ' + b.slice(m[0].length);
  if ((m = b.match(C_NA))) return m[1] + ' x ' + b.slice(m[0].length);
  if ((m = b.match(C_LEAD))) return (m[1] ? 6 : m[2] ? 12 * m[2] : COUNT_W[m[3].toLowerCase()]) + ' x ' + b.slice(m[0].length);
  const ml = b.match(/^\(?\s*(\d{1,3})\s*\)?\s*(x|×|pcs?|units?|sets?)?\s+(?=\S)/i), modelLead = ml && isModelLead(ml[1], b.slice(ml[0].length), ml[2]);
  if (!modelLead && (/^\(?\s*\d{1,3}\s*\)?\s*(x|×|pcs?|units?|sets?)?\s+(?!(inch|inches|in|ft|feet|foot|mm|cm|m|k|w|kva|wh)\b)(?=[a-z(])/i.test(b) || /^(x|×)\s*\d/i.test(b) || /^\d{1,3}\s*(x|pcs?|units?|sets?)\s+\S/i.test(b))) return raw;
  if (/\bapple\s?box/i.test(b) && /\b(full|half|quarter|pancake)\b/i.test(b)) return raw;   // "4 full, 4 half": read by the apple box rule
  if ((m = b.match(/^(.*?[a-z)])\s+(mga\s+)?(\d{1,2})$/i)) && +m[3] > 0 && bareTailOk(m[1], m[3], !!m[2])) return +m[3] + ' x ' + m[1].trim();
  for (const re of C_TAIL) if ((m = b.match(re)) && +m[1] > 0 && /[a-z]{2}|[a-z]\d/i.test(b.slice(0, m.index))) return +m[1] + ' x ' + b.slice(0, m.index).trim();
  if ((m = b.match(C_TAILW)) && /[a-z]{3}/i.test(b.slice(0, m.index))) return COUNT_W[m[1].toLowerCase()] + ' x ' + b.slice(0, m.index).trim();
  if ((m = b.match(C_XMID))) return +m[2] + ' x ' + m[1] + ' ' + m[3];
  if ((m = b.match(C_MID)) && +m[2] > 0) return +m[2] + ' x ' + m[1] + ' ' + m[3];
  return raw;
}
const isCounted = p => /^\s*\d{1,2}\s+\d{3,4}[bcdx]\b/i.test(p) || /^\s*\d{1,3}\s*x\s/i.test(leadCount(p)) || /^\s*\d{1,3}\s*(?:pcs?|units?|sets?)?\s+(?!(inch|inches|in|ft|feet|foot|mm|cm|m|k|w|kva|wh)\b)[a-z]/i.test(p);
// cut at the separators that are not inside brackets
function cutAt(line, re) {
  const out = []; let d = 0, cur = '';
  for (let i = 0; i < line.length; i++) {
    const ch = line[i]; if (ch === '(' || ch === '[') d++; if (ch === ')' || ch === ']') d = Math.max(0, d - 1);
    const m = !d && line.slice(i).match(re);
    if (m) { out.push(cur); cur = ''; i += m[0].length - 1; } else cur += ch;
  }
  out.push(cur); return out.map(x => x.trim()).filter(Boolean);
}
const GENERIC_PART = /^(?:zoom|prime|macro|wide|standard|baby|full|half|quarter|pancake|black|white|silver|red|blue|grid|silk|frame|arm|head|grip\s?heads?|charger|case|stand|cable|cables|lens|lenses|full\s?frame|proje\w+\s+mount|softbox|egg\s?crate|fresnel|fluid\s?heads?)(?:\s+(?:lens|lenses|set|only))?$|^(?:receivers?|recievers?|transmitters?)\b/i;
// "4 c-stands, 10 sandbags, 2 apple boxes" -> one line per item. A line is split only when its parts are items on their own
// ("Tripod Set (Standard, Baby, Hi-Hat)" and "500B w/ fresnel, softbox" stay whole and are read by the rules in planOne).
function splitItems(M, raw, ctx) {
  let b = String(raw).replace(/^\s*[-*•·–]+\s*/, '').trim(); { const tl = b.match(TITLE_LINE); if (tl && isCounted(tl[1])) { b = tl[1]; raw = b; } }
  if (SECTION.test(b)) { b = b.replace(SECTION, ''); raw = b; }
  { const m = !/\b(with|w\/)/i.test(b) && b.match(/^(.*\b(?:soft\s?box|light\s?dome|parabolic)\s+)((?:60|70|90|120|150)(?:\s*(?:,|&|and)\s*(?:60|70|90|120|150))+)\s*$/i); if (m) return m[2].split(/\D+/).filter(Boolean).map(z => m[1] + z); }   // "Lightdome 90 & 120"
  if (/\sor\s/i.test(b) || /\b(?:vari\w*\s*nd|vnd)\b.*\bpolari/i.test(b) || /\b(?:flags?|gobos?)\b[^,]*\bsurvival\s?kit/i.test(b) || b.startsWith(PROD_MARK.trim()) || b.includes('|') || nonGear(b, null) || ctx.learned[normPhrase(b)] || /^\W*(?:[a-z&]+\W+){0,3}[a-z&]+\W*$/i.test(b) && HEADING2.test(b) && HEADING.test(b)) return [raw];
  const known = p => {   // 2 = an item on its own, 1 = something we can ask about, 0 = not readable alone
    const t = p.replace(/^\s*\d{1,3}\s*(?:x|pcs?|units?|sets?)?\s+/i, '').replace(/\(.*?\)/g, ' ').trim();
    if (GENERIC_PART.test(t) || !/[a-z]{3}|[a-z]\d|\d[a-z]/i.test(t) || /^\d+(?:mm|cm|m|ft|in|w|k)$/i.test(t)) return 0;
    const o = planOne(M, leadCount(p), ctx); if (!o) return 0;
    if (o.mark === 'cons') return 0; if (o.mark === 'crew') return 2;
    if (o.items.length && o.items[0].charged) return 2;
    return o.options.length ? 1 : 0;
  };
  const go = (text, seps) => {
    if (!seps.length) return [text];
    const parts = cutAt(text, seps[0]); const next = () => go(text, seps.slice(1));
    if (parts.length < 2 || parts.length > 40) return next();
    if (/\b(with|w\/|c\/w|incl\.?|including|for)(?=\s|$)/i.test(parts[0]) && !parts.slice(1).every((p, i) => !ACCESSORY.test(p.replace(/\b(with|w\/).*$/i, '')) && (isCounted(p) || /[,;]/.test(String(seps[0])) && known(p) === 2))) return next();   // a main item and its accessories
    if (/\bapple\s?box/i.test(text) && parts.every(p => /\b(full|half|quarter|pancake)\b/i.test(p))) return next();
    const counted = parts.filter(isCounted).length, k = parts.map(known), ok = k.filter(x => x).length, sure = k.filter(x => x === 2).length;
    if (String(seps[0]).includes('\\/') && counted !== parts.length) return next();   // "A / B" means either one, unless each has its own count
    const yes = counted === parts.length || (counted >= 2 && ok >= 2) || ok === parts.length || (sure >= 2 && ok >= parts.length - 1 && parts.length > 2);
    if (!yes) return next();
    return parts.flatMap(p => go(p, seps.slice(1)));
  };
  const out = go(b, [/^\s*[,;]\s*/, /^\s+\+\s+/, /^\s+\/\s+/, /^\s+(?:and|&|at|tsaka|saka)\s+/i]);
  if (out.length > 1) { const e = b.match(ALL_EACH), n = e && (e[1] || e[2]); if (n && !out.slice(0, -1).some(isCounted)) return out.map((p, i) => n + ' x ' + (i === out.length - 1 ? p.replace(ALL_EACH, '') : p)); }   // "super clamp, gator clamp 6 each"
  return out.length > 1 ? out : [raw];
}
// a set sold as several pieces: "20 radios" is 2 sets of 10, "4 pcs Aputure MC" is one 4-light kit
function piecesToSets(M, o, typed) {
  if (!o || !o.items.length || o.items[0].role !== 'main' || o.learned) return o;
  const it = o.items[0], m = String((M.items[it.name] || {}).inc || '').match(/\b(\d{1,2})[\s-]?(?:light|bulb|lamp|tube|radio)s?\s+(?:kit|per\s+set|set)\b/i), pack = m ? +m[1] : 0;
  if (pack < 2 || it.q < 2 || /\b(sets?|kits?)\b/i.test(String(typed).replace(/\bpcs?\.?\s+kit\b/i, ''))) return o;
  const n = Math.ceil(it.q / pack), asked = it.q; it.q = n; o.q = n;
  o.why = 'Asked for ' + asked + ': ' + pack + ' in each set, so ' + n + (n > 1 ? ' sets' : ' set') + (o.why ? '. ' + o.why : ''); return o;
}
function planOne(M, raw, ctx) {
  const { opt, learned } = ctx, on = from => !(opt.hold && from.length && from.every(f => f === opt.hold));
  let line = String(raw).replace(/\s+/g, ' ').trim();
  { const dm = line.match(new RegExp('^(.*?[a-z0-9)])[\\s,(–-]+(?:on\\s+)?(?:' + NG_MONTH + '\\s+\\d{1,2}(?:\\s*(?:-|–|to|&|,|and)\\s*\\d{1,2})*(?:,?\\s*\\d{4})?|\\d{1,2}\\s+' + NG_MONTH + ')\\)?\\s*$', 'i')); if (dm && !NG_DATE.test(line) && /[a-z]{3}/i.test(dm[1])) line = dm[1].trim(); }
  const prod = line.startsWith(PROD_MARK); if (prod) line = line.slice(PROD_MARK.length).trim();
  let qm = line.match(/^[-*•·]?\s*(\d{1,3})\s*(?:x|pcs?|sets?)?\s+(?!(?:kva|ft|feet|foot|inch|inches|in|mm|cm|m|k|w|wh|kg|lbs?)\b)(?=\S)/i);   // "125 KVA Genet": 125 is the size, not how many
  if (qm && isModelLead(qm[1], line.slice(qm[0].length), (qm[0].match(/\d\s*(x|pcs?|sets?)\b/i) || [])[1])) qm = null;   // "004 Light Stand", "416 mic": a model number, not how many
  const q0 = qm ? +qm[1] : 1; let body = qm ? line.slice(qm[0].length) : line;
  const base = { raw: line, q: q0, key: normPhrase(line), options: [] };
  if (!prod && learned[base.key] && M.items[learned[base.key]]) { const n = learned[base.key]; return mkOut(base, [{ name: n, q: q0, role: 'main', charged: true }], 'exact', 'You matched this before', [n], { learned: true }); }   // Adam's own answer comes first
  if (prod) return mkOut(base, [], 'prod', whyTheirs(line), []);
  if ((HEADING.test(body) && !/\d/.test(body)) || (!qm && HEADING2.test(body) && !/\d/.test(body))) return mkOut(base, [], 'skipped', 'Heading', []);
  if (/^\d{3}(\s*[,&/]\s*\d{3}|\s+and\s+\d{3})*$/.test(body.trim()) && on(['spec'])) return mkOut(base, [], 'cons', 'Gel number: a production item, the client usually brings it. Pick one of ours if you need it from us', []);
  if (/\brolls?\b/i.test(body) && /\b\d{3}\b/.test(body) && !/\b(gi|wire|tape|cable|ethernet|paper|rope|gaff)\b/i.test(body) && on(['spec'])) return mkOut(base, [], 'cons', 'Gel roll: a production item, the client usually brings it. Pick one of ours if you need it from us', []);
  body = tidy(body).replace(/\s+/g, ' ').trim();
  { const tl = body.match(TITLE_LINE); if (tl && (!tl[1] || /\b(day|tvc|mv|avp|shoot|project|film|episode|ep|unit|phase|\d{4})\b/i.test(tl[1])) && !isCounted(tl[1])) return mkOut(base, [], 'skipped', 'Heading', []); }
  if (/^(?:unit|day|scene|location|loc|ep|episode)\s*#?\d{1,3}$/i.test(line)) return mkOut(base, [], 'skipped', 'Heading', []);
  if (/^(?:gaffers?|light\s?m[ae]n|sound\s?m[ae]n)$/i.test(body.trim()) || (/^(?:grips?|key\s?grips?|best\s?boys?|electricians?|sparks|riggers?|camera\s?assistants?|focus\s?pullers?|1st\s?ac|2nd\s?ac|loaders?|dit|data\s?wranglers?|production\s?assistants?|drivers?|utility|crew|techs?|technicians?|operators?|boom\s?operators?|camera\s?operators?)$/i.test(body.trim()) || (qm && /^pas?$/i.test(body.trim())))) return mkOut(base, [], 'crew', 'Looks like a crew request', []);
  { const lm = body.trim().match(/^(\d{3,4})\s*(?:w|watts?)?$/i);   // a bare light number ("1200"): which one?
    if (lm && on(['spec'])) { const o = Object.keys(M.items).filter(n => M.items[n].sec === 'LIGHTING' && new RegExp('(?<![\\w.])' + lm[1] + '[a-z]?(?![\\w.])', 'i').test(n)); if (o.length) return mkOut(base, [], 'unsure', 'Which ' + lm[1] + '? Pick one of ours, or Arrowhead will check', o.slice(0, 4)); } }
  if (on(['spec']) && /\b(par\s?cans?|par\s?(?:16|20|30|38|46|56|64)|red\s?heads?|blondes?|tungsten|mole[\s-]?richardson|dedo\s?lights?)\b/i.test(body) && !/\b(led|nanlite|nanlux|aputure|amaran|godox)\b/i.test(body)) return mkOut(base, [], 'unsure', 'We do not list tungsten lights (par cans, redheads): Arrowhead will check. Our LED lights are below', ['Nanlux 1200B', 'Nanlite 1200C', 'Nanlite 720B'].filter(n => M.items[n]));
  const ng = nonGear(body, qm); if (ng) return mkOut(base, [], 'skipped', ng, []);
  { const rr = realRules(M, body, base, q0, qm); if (rr) return rr; }
  const head = body.replace(/\(.*?\)/g, ' ').replace(/\b(w\/|with|for|and)\b.*$/i, '').trim();
  // production / consumables, read on the whole line so "Gels (216, 250, 228)" stays one line
  if (on(['spec']) && (NOT_OURS.test(head) || /\bfl[uo]+rescent\b|\bgarbage\s+bags?\b|\btrash\s+bags?\b/i.test(head)))
    return mkOut(base, [], 'cons', 'Production item: the client usually brings it. Pick one of ours if you need it from us', []);
  if (/\b(lav(alier|s)?|lapel)\b|\bwireless\s+(mic|lav)/i.test(body)) return mkOut(base, [], 'unsure', 'Not on our list', []);
  let text = body.replace(/\b\d+\s*(°|deg(rees?)?)\b/gi, ' ').replace(/\b1\.2\s*k?\s*nanlux\b|\bnanlux\s+1\.2\s*k?\b/gi, 'Nanlux 1200B').replace(/\bmini\s+(century|c[\s-]?stand)\b/gi, 'Baby C-stand').replace(/\bvari[\s-]?nd\b/gi, 'variable ND')
    .replace(/\bforza\s+/gi, '').replace(/\b\d[.,]\d\s?x\s?\d[.,]\d\s?m\b/gi, ' ').replace(/\b(combo\s+stand)\s+\d\s?-?\s?ways?\b/gi, '$1').replace(/\b(c[\s-]?stand)\s+40\s?("|”|in\b|inch(es)?)/gi, '$1')
    .replace(/\bpavo\s?tubes?\s?x\s*(15|30)\b['’]?s?/gi, 'Nanlite PavoTube II $1X').replace(/\b(15|30)['’]?s?\s+pavo\s?tubes?\s?x\b/gi, 'Nanlite PavoTube II $1X');
  if (/\bc[\s-]?stand\s+(?:20|30)\s?("|”|in\b|inch(es)?)/i.test(text) && M.items['Baby C-stand']) return mkOut(base, [{ name: 'Baby C-stand', q: q0, role: 'main', charged: true }], 'swap', 'Closest we have: our Baby C-stand (short arm)', ['Baby C-stand', 'C-stand']);
  if (/^\s*nd\s?\d{1,2}\s*$/i.test(text)) return mkOut(base, [], 'unsure', 'Which ND? We carry ND sets: pick one', ['Neewer 4x5.65 ND Filter Kit', 'Vaxis IRND Set', 'Vaxis VND-CPL Red'].filter(n => M.items[n]));
  if (/\b24\s?x\s?36\b/i.test(text) && /\b(flags?|cutters?)\b/i.test(text) && M.items['2x3 Blank Panel']) return mkOut(base, [{ name: '2x3 Blank Panel', q: q0, role: 'main', charged: true }], 'swap', 'Closest we have: 24x36in is 2x3ft, our 2x3 Blank Panel', ['2x3 Blank Panel', '4x4 Floppy']);
  // ---- survival kit without a size: ask which one (the line may also hold other items: expandRows splits those off) ----
  if (on(['spec']) && /\bsurvival\s?kits?\b/i.test(text) && !/\b2\s?x\s?(3|1\.5)\b/i.test(text)) { const o = ['2x3 Survival Kit', '2x1.5 Survival Kit'].filter(n => M.items[n]); if (o.length) return mkOut(base, [{ name: o[0], q: q0, role: 'main', charged: true }], 'swap', 'Which survival kit size? Closest we have: the 2x3, or pick the 2x1.5' + (/cucoloris|cookie/i.test(text) ? ' (the 2x3 has the wood cucoloris)' : ''), o); }
  // ---- a lens SET we do not carry (Cooke, Zeiss, Arri...): never one single lens; offer our prime sets ----
  if (on(['spec']) && /\b(lens(es)?\s*(set|kit)|prime\s*set|set\s+of\s+(prime\s+)?lenses|lenses\s*set)\b/i.test(text) && !Object.keys(M.items).some(n => /Set$/.test(n) && /^LENSES$/.test(M.items[n].sec) && words(n).filter(w => !GENERIC.has(w) && !/^\d/.test(w) && w !== 'prime').some(w => words(text).includes(w)))) {
    const o = ['DZOFilm Arles Prime Set', 'NISI Athena Prime Set', 'DZOFilm Vespid Prime Set', 'Sigma Art Prime Set'].filter(n => M.items[n]);
    if (o.length) return mkOut(base, [], 'unsure', 'We do not carry that lens set: pick one of our prime sets, or Arrowhead will confirm', o);
  }
  // ---- intercom (Solidcom...): our WiTalk, never black backing ----
  if (on(['spec']) && /\b(solidcom|hollyland|intercom|talkback|comm\s?system)\b/i.test(text) && !WVIDEO.test(text) && !/witalk/i.test(text) && M.items['Saramonic WiTalk Intercom (5-way)']) return mkOut(base, [], 'unsure', 'We do not carry that intercom. Closest we have: our Saramonic WiTalk (5-way). Arrowhead will confirm', ['Saramonic WiTalk Intercom (5-way)']);
  // ---- wireless video (DJI, Hollyland, Teradek...): not a monitor; Arrowhead confirms ----
  if (on(['spec']) && (WVIDEO.test(text) || /\bwireless\b/i.test(text)) && (WVIDEO.test(text) || /\b(video|monitor|system|transmitters?|receivers?|hdmi|sdi|dji|teradek|accsoon)\b/i.test(text)) && !/\b(focus|nucleus|follow)\b|\bmonitors?\s+(?:with|w\/)/i.test(text) && !/\b(mic|mics|lav|lavs|intercom|solidcom|witalk|talkback|radio|walkie|audio|sound)\b/i.test(text))
    return mkOut(base, [], 'unsure', 'Wireless video: Arrowhead will confirm. Closest we have: our Accsoon CineView transmitters', ['Accsoon CineView HDMI Transmitter', 'Accsoon CineView SDI Transmitter'].filter(n => M.items[n]));
  // ---- a light we do not carry (Godox MG1200Bi, Knowled AM1600R...): ask about the LIGHT first, offer our closest lights, then the accessories ----
  { const headL = text.replace(/\s(?:w\/|with|c\/w|\+|&)\s.*$/i, ' ').replace(/\b\d{1,2}\s?x\s?\d{1,2}\b/gi, ' '), mdl = (headL.match(/\b[a-z]{0,3}\d{3,5}[a-z]{0,3}\b|\b[a-z]{1,3}\d{1,2}k\b/i) || [])[0];
    if (on(['spec']) && mdl && /\b(godox|knowled|aputure|amaran|arri|astera|litepanels?|kino\s?flo|dedolight|sumray|creamsource|rotolight|quasar|tolifo|colbor|yongnuo|jinbei)\b/i.test(headL) && !Object.keys(M.items).some(n => /^LIGHTING$/.test(M.items[n].sec) && words(n).includes(mdl.toLowerCase()))) {
      const tgt = /k$/i.test(mdl) && /^\D{0,3}\d{1,2}k$/i.test(mdl) ? 1000 * parseInt(mdl.replace(/\D/g, '')) : parseInt(mdl.replace(/\D/g, '')), watt = n => { const m = n.match(/\b(\d{2,4})[bc]?\b/i); return m ? +m[1] : 0; };
      const o = Object.keys(M.items).filter(n => M.items[n].sec === 'LIGHTING' && /^(Nanlux|Nanlite)/.test(n) && !/pavo|mixpanel|bulb|tube/i.test(n)).sort((a, b) => Math.abs(watt(a) - tgt) - Math.abs(watt(b) - tgt) || planRate(M, b) - planRate(M, a)).slice(0, 4);
      if (o.length) return mkOut(base, [], 'unsure', 'We do not carry that light: pick our closest, then tell us which accessories (Arrowhead will confirm)', o);
    } }
  // ---- several items in one line: tripod set ----
  if (/\btripods?\b/i.test(text) && /\b(baby|hi[\s-]?hat|high\s?hat)\b/i.test(text) && on(['spec'])) {
    const kinds = []; for (const t of text.toLowerCase().replace(/\btripods?|\bset\s?up\b|\bset\b/g, ' ').split(/[,&/]|\band\b|\+/)) { const k = tripKind(t); if (k && !kinds.includes(k)) kinds.push(k); }
    if ((/\b(standard|full)\b/i.test(text) || /\btripods?\s*[,&+]/i.test(text)) && !kinds.includes('std')) kinds.unshift('std');
    const items = [];
    for (const k of kinds) {
      if (k === 'std') { const std = ['Sachtler Video 20P Tripod', 'Sachtler Video 18SB Tripod'].filter(n => M.items[n]); let left = q0; for (const n of std) { if (left <= 0) break; const t = Math.min(left, M.items[n].max || 1); items.push({ name: n, q: t, role: 'main', charged: true }); left -= t; } if (left > 0 && M.items['Sachtler Ace XL II Tripod']) items.push({ name: 'Sachtler Ace XL II Tripod', q: left, role: 'main', charged: true }); }
      else { const n = have(M, k === 'baby' ? 'Baby Tripod (100mm bowl)' : 'Hi-hat (75 / 100mm bowl)'); if (n) items.push({ name: n, q: q0, role: 'main', charged: true }); }
    }
    if (items.length >= 2) return mkOut(base, items, 'swap', 'Tripod set: ' + items.map(i => i.q + ' ' + i.name).join(', '), ['Sachtler Video 20P Tripod', 'Sachtler Video 18SB Tripod', 'Sachtler Ace XL II Tripod', 'Sachtler Ace M Tripod'].filter(n => M.items[n]), { ask: null });
  }
  // ---- "A + B": both parts are items (Canon New FD Prime Set + Zoom lens) ----
  if (/\)?\s\+\s/.test(text) && on(['J3'])) {
    const [a, b] = text.split(/\s\+\s/); const ra = planOne(M, q0 + ' x ' + a, ctx);
    if (ra.items.length === 1 && ra.name) {
      const prefix = words(ra.name).filter(w => !GENERIC.has(w) && !BRAND_SKIP.has(w) && !/^\d/.test(w)).join(' ');
      const rb = planOne(M, q0 + ' x ' + prefix + ' ' + b, ctx);
      if (rb.name && rb.name !== ra.name && rb.items.length) return mkOut(base, ra.items.concat(rb.items.map(i => Object.assign({}, i, { q: q0 }))), ra.mark === 'exact' && rb.mark === 'exact' ? 'exact' : 'swap', 'Two items: ' + ra.name + ' and ' + rb.name, ra.options);
    }
  }
  // ---- apple boxes: "4 full, 4 half and 4 quarter" is 4 sets ----
  if (/\bapple\s?box/i.test(text) && M.items['Apple Box Set'] && on(['spec'])) {
    const ns = [...text.toLowerCase().matchAll(/\b(\d{1,2}|one|two|three|four|five|six|seven|eight|nine|ten|twelve)\s*(?:x\s*)?(?:full|half|quarter|pancake)/g)].map(m => PLAN_NUM[m[1]] || +m[1])
      .concat([...text.toLowerCase().matchAll(/\b(?:full|half|quarter|pancake)s?\s*(?:x|×)\s*(\d{1,2})\b/g)].map(m => +m[1]));
    const q = ns.length ? Math.max(...ns) : q0;
    return mkOut(Object.assign({}, base, { q }), [{ name: 'Apple Box Set', q, role: 'main', charged: true }], 'exact', ns.length > 1 ? 'Full, half and quarter come in each set: ' + q + ' sets' : '', ['Apple Box Set']);
  }
  // ---- generators ----
  if (on(['spec']) && (/\bgen\s?set\b|\bgenerator\b|\b\d+(\.\d+)?\s?kva\b/i.test(text)) && !/operator|cable|assist/i.test(text)) {
    const gens = Object.keys(M.items).filter(n => /generator$/i.test(n) && /kva/i.test(n)), kv = (text.match(/(\d+(?:\.\d+)?)\s?kva/i) || [])[1];
    const hit = kv && gens.find(n => new RegExp('\\b' + Math.round(+kv) + 'kva', 'i').test(n));
    if (hit && +kv === Math.round(+kv)) return mkOut(base, [{ name: hit, q: q0, role: 'main', charged: true }], 'exact', '', [hit].concat(gens.filter(n => n !== hit)));
    if (gens.length) return mkOut(base, [], 'unsure', kv ? 'We carry 4 KVA and 12 KVA: pick one' : 'Which generator size?', gens);
  }
  // ---- a light written with its accessories ("Nanlite 500B w/ fresnel, softbox, 90 spotlight"): the light is always kept ----
  const lw = on(['spec']) && text.match(/^(.+?)\s+(?:w\/|with|c\/w)\s+(.+)$/i);
  if (lw && /\b(softbox|spot\s?light|fresnel|lantern|projection|projector)\b/i.test(lw[2])) {
    const rh = planOne(M, q0 + ' x ' + lw[1], ctx), mi = rh.items.length === 1 && rh.items[0].charged && M.items[rh.items[0].name];
    if (mi && /LIGHT/.test(mi.sec) && !/softbox|dome|projector|fresnel/i.test(mi.name)) {
      const items = [rh.items[0]], missing = [];
      for (const seg of lw[2].split(/,|&|\band\b|\+/i).map(x => x.trim()).filter(Boolean)) {
        const lens = seg.replace(/\b(a|an|the|lens|our)\b/gi, ' ').replace(/\s+/g, ' ').trim(), size = (seg.match(/\b(60|70|90|120|150)\b/) || [])[1];
        if (/^fresnel$/i.test(lens) || /^fresnel\b/i.test(lens) && !/spot/i.test(lens)) { const f = fresnelFor(M, mi.name); if (f && M.items[f]) items.push({ name: f, q: rh.items[0].q, role: 'addon', charged: true }); else missing.push(lens); }
        else if (/^lantern\b/i.test(lens) && M.items['Lantern Softbox']) items.push({ name: 'Lantern Softbox', q: rh.items[0].q, role: 'addon', charged: true });
        else if (/\b(projection\s*mount|projector)\b/i.test(seg) && (seg.match(/\b(19|36)\b/) || [])[1] && M.items['Nanlite ' + seg.match(/\b(19|36)\b/)[1] + '° Spotlight Projector']) items.push({ name: 'Nanlite ' + seg.match(/\b(19|36)\b/)[1] + '° Spotlight Projector', q: rh.items[0].q, role: 'addon', charged: true });
        else if (/\b(projection|projector|spot\s?light)(\s*mount)?\b/i.test(seg) && !/\b\d{2}\s?°?\s*(deg|degree)?\b.*\b(projector|spot)/i.test(seg) && (projectorFor(M, mi.name) || /^Nanlux/.test(mi.name))) { const pj = projectorFor(M, mi.name); if (pj) items.push({ name: pj, q: rh.items[0].q, role: 'addon', charged: true }); else missing.push('projector (we have none that fits a Nanlux)'); }   // "with projection mount": the projector that fits this light
        else if (/\bsoftbox\b/i.test(seg) && size && M.items['Parabolic Softbox ' + size]) items.push({ name: 'Parabolic Softbox ' + size, q: 1, role: 'addon', charged: true });
        else if (lens) missing.push(lens.replace(/\s*(w\/|with)\s*$/i, ''));
      }
      const nw = new Set(words(mi.name)), odd = words(lw[1].replace(/^[\s(]*\d+\s*[)x]?\s*(pcs?|x)?\s*/i, '')).filter(w => !nw.has(w) && !/^\d+$/.test(w));   // "Forza 60" answered with our 60B is a swap
      const o = mkOut(base, items, missing.length || (rh.mark === 'exact' && odd.length) ? 'swap' : rh.mark, rh.mark === 'exact' && odd.length && !missing.length ? 'Closest we have: ' + mi.name : rh.why, rh.options); if (missing.length) { o.missing = missing; o.why = 'Not matched: ' + missing.join(', ') + '. Tell us which one, or Arrowhead will confirm'; } return o;
    }
  }
  // ---- softboxes by another brand ("Aputure Light Dome 150") ----
  if (on(['spec']) && /\b(light\s*dome|lantern|chimera|dome|soft\s?box)\b/i.test(text) && !/parabolic|strip|rapid/i.test(text) && !/\b(nanlite|nanlux|godox|aputure|amaran|forza|evoke)\b.*\b\d{2,4}\s?[a-z]{0,2}\s+(w\/|with)\s/i.test(text)) {
    const sizeN = (text.match(/\b(\d{2,3})(?:\s?cm)?\b/) || [])[1], boxes = Object.keys(M.items).filter(n => /softbox|dome\x20ball/i.test(n));
    const near = sizeN && M.items['Parabolic Softbox ' + sizeN] ? 'Parabolic Softbox ' + sizeN : null;
    if (!(M.items[text.trim()] || /^(lantern softbox|soft dome ball)/i.test(text))) {
      const opts = (near ? [near] : []).concat(boxes.filter(n => n !== near));
      if (near) return mkOut(base, [{ name: near, q: q0, role: 'main', charged: true }], 'swap', 'Closest we have: our softbox in the same size', opts.slice(0, 4));
      return mkOut(base, [], 'unsure', 'Pick a softbox', opts.slice(0, 4));
    }
  }
  // ---- jimmy jib, vari nd, 80mm handheld ----
  if (/\bjimmy\s?jib\b/i.test(text) && M.items['Jimmy Jib 8ft Ronin Package']) return mkOut(base, [{ name: 'Jimmy Jib 8ft Ronin Package', q: q0, role: 'main', charged: true }], 'exact', '', ['Jimmy Jib 8ft Ronin Package']);
  if (/\b\d{2}\s?mm\b.*\b(handheld|hand\s?held)\b/i.test(text) && !/radio|walkie/i.test(text)) return mkOut(base, [], 'unsure', 'We are not sure what this is: Arrowhead will confirm', []);
  if (on(['spec']) && /\b(bnc|sdi|hdmi|xlr|coax|rg-?59|rj-?45|ethernet|cat-?\s?[56]|video|signal)\b/i.test(text) && /\b(cables?|cords?|leads?|wires?)\b/i.test(text) && !/\bextension\b/i.test(text)) return mkOut(base, [], 'unsure', 'We do not list signal cables: Arrowhead will confirm', []);
  if (on(['spec']) && /\bronin\s?2?\s+stand\b/i.test(text) && M.items['Ronin 2 Stand']) return mkOut(base, [{ name: 'Ronin 2 Stand', q: q0, role: 'main', charged: true }], 'exact', '', ['Ronin 2 Stand', 'DJI Ronin 2 Full Kit']);
  // ---- frames, silks and butterflies ----
  const sz = (text.match(/\b(\d{1,2}x\d{1,2})\b/i) || [])[1];
  if (sz && on(['spec'])) {
    const S = sz.toLowerCase(), withFrame = /\b(with|w\/|w)\s*(a\s+)?frame\b|\bframe\s+(with|w\/)\s*silk|\bframe\s+and\b/i.test(text), noFrame = /\b(without|w\/o|wo|no)\s+frame\b/i.test(text);
    const mk = (n, why) => M.items[n] ? mkOut(base, [{ name: n, q: q0, role: 'main', charged: true }], 'exact', why || '', [n]) : null;
    // a butterfly (with silk) is our Butterfly, a frame WITH silk: never the bare Silk. Grid = Grid Cloth; egg crate is not ours
    if (/\bbutterfl(y|ies)\b/i.test(text)) {
      if (M.items[S + ' Butterfly']) {
        const items = [{ name: S + ' Butterfly', q: q0, role: 'main', charged: true }], missing = []; let rest = text;
        if (/\bgrid(\s?cloth)?\b/i.test(text)) { if (M.items[S + ' Grid Cloth']) items.push({ name: S + ' Grid Cloth', q: q0, role: 'addon', charged: true }); else missing.push('grid'); rest = rest.replace(/\bgrid(\s?cloth)?\b/gi, ' '); }
        if (/\begg\s?-?crates?\b/i.test(text)) { missing.push('egg crate'); rest = rest.replace(/\begg\s?-?crates?\b/gi, ' '); }
        const o = mkOut(base, items, 'exact', '', [S + ' Butterfly']);
        for (const m of missingParts(M, rest, o)) if (!missing.includes(m)) missing.push(m);
        if (missing.length) { o.missing = missing; o.mark = 'swap'; o.why = 'Not matched: ' + missing.join(', ') + '. Tell us which one, or Arrowhead will confirm'; }
        return o;
      }
      const want = parseInt(S), bf = Object.keys(M.items).filter(n => /^\d+x\d+\x20Butterfly$/.test(n)).sort((a, b) => parseInt(a) - parseInt(b)), up = bf.filter(n => parseInt(n) >= want), dn = bf.filter(n => parseInt(n) < want).reverse();
      const o = up.concat(dn).slice(0, 4);
      if (o.length) return mkOut(base, [{ name: o[0], q: q0, role: 'main', charged: false }], 'unsure', 'We do not have ' + S + ': pick the closest (' + o[0].split(' ')[0] + ' is the next size up)', o);
    }
    const addFrame = r => { if (r && withFrame && M.items[S + ' Tubular Frame']) r.items.push({ name: S + ' Tubular Frame', q: q0, role: 'addon', charged: true }); return r; };
    if (/\bblack\s?backing\b/i.test(text) && !/butterfly|silk|bounce/i.test(text) && M.items[S + ' Blackbacking']) return addFrame(mk(S + ' Blackbacking'));
    if (/\b(ultra|super)\s?bounce\b/i.test(text) && !/butterfly|silk/i.test(text) && M.items[S + ' Ultrabounce']) {
      const r = mk(S + ' Ultrabounce'); if (/super/i.test(text)) { r.mark = 'swap'; r.why = 'Closest we have: our ' + S + ' Ultrabounce'; } return addFrame(r);
    }
    if (/\bsilk\b/i.test(text) && !/ultra|black|net|grid\s?cloth/i.test(text) && !M.items[S + ' Silk'] && M.items[S + ' Butterfly'] && !/\bframe\s+only|\bonly\b/i.test(text)) {
      const r = mk(S + ' Butterfly', 'Closest we have: we carry no ' + S + ' silk on its own, our ' + S + ' Butterfly is a frame with silk'); r.mark = 'swap';
      if (/\bgrid\b/i.test(text) && M.items[S + ' Grid Cloth']) r.items.push({ name: S + ' Grid Cloth', q: q0, role: 'addon', charged: true }); return r;
    }
    if (/\bsilk\b/i.test(text) && !/ultra|black|net|grid\s?cloth/i.test(text)) { const r = withFrame || /\bframe\s+with\s+silk/i.test(text) ? mk(S + ' Butterfly', 'A silk on a frame is our ' + S + ' Butterfly') : mk(S + ' Silk'); if (r) { const g = /\bgrid\b/i.test(text) && M.items[S + ' Grid Cloth']; if (g) r.items.push({ name: S + ' Grid Cloth', q: q0, role: 'addon', charged: true }); return r; } }
    if (/\bframe\b/i.test(text) && /\bonly\b|^\s*\d+x\d+\s+frame\s*$/i.test(text) && !/silk|black|ultra|net|grid|butterfly|panel|floppy/i.test(text)) { const r = mk(S + ' Tubular Frame'); if (r) return r; }
  }
  // ---- a normal read ----
  let r = readLine(M, (qm ? q0 + ' x ' : '') + text, learned); if (!r) return mkOut(base, [], 'skipped', 'Not a gear line', []);
  let out = mkOut(r, itemsOf(r), r.mark, r.why, r.options);
  if (sz && out.items.length && on(['spec']) && /\b(with|w\/)\s+(a\s+)?frame\b/i.test(text)) {   // black backing / ultrabounce / net WITH a frame: the frame is its own item
    const S = sz.toLowerCase(), f = M.items[S + ' Tubular Frame'], mn = out.items[0].name;
    if (f && mn.toLowerCase().startsWith(S) && !/butterfly|tubular/i.test(mn)) out.items.push({ name: S + ' Tubular Frame', q: q0, role: 'addon', charged: out.items[0].charged });
  }
  // light + Fresnel / softboxes / easyrig written on the same line
  if (out.items.length && out.items[0].charged) {
    const mn = out.items[0].name;
    if (on(['spec']) && /\b(w\/|with|and)\s+fresnel/i.test(text) && /^Nan(lux|lite)/.test(mn)) { const f = fresnelFor(M, mn); if (M.items[f]) out.items.push({ name: f, q: out.items[0].q, role: 'addon', charged: true }); }
    if (on(['spec']) && M.items[mn] && /^CAMERAS?$/.test(M.items[mn].sec) && /\b(and|with|w\/|\+|plus)\s+(a\s+|our\s+)?(standard\s+)?tripods?\b/i.test(text) && !out.items.some(i => /tripod/i.test(i.name))) { const t = have(M, 'Sachtler Video 20P Tripod'); if (t) out.items.push({ name: t, q: q0, role: 'addon', charged: true }); }
    if (on(['J4']) && /\bwith\s+parabolic\b/i.test(text) && /^Nan(lux|lite)/.test(mn)) for (const s of text.match(/\b(60|70|90|120|150)\b/g) || []) if (M.items['Parabolic Softbox ' + s]) out.items.push({ name: 'Parabolic Softbox ' + s, q: 1, role: 'addon', charged: true });
    if (on(['J3']) && /\beasy\s?rig\b/i.test(text) && /Ronin 2 Full Kit/.test(mn) && M.items['Digitalfoto Easyrig']) out.items.push({ name: 'Digitalfoto Easyrig', q: 1, role: 'addon', charged: true });
  }
  // sizes missing: "Nanlite Parabolic Softbox", "extension cables": ask which one
  if (on(['J3']) && /\bparabolic\b/i.test(text) && !/\b\d{2,3}\b/.test(text)) { const o = Object.keys(M.items).filter(n => /softbox/i.test(n)); return mkOut(base, [], 'unsure', 'Which size?', o.slice(0, 6)); }
  if (on(['J4']) && /\bextension\s+cables?\b/i.test(text) && !/\b\d+\s?m\b/i.test(text)) { const o = Object.keys(M.items).filter(n => /extension/i.test(n)); return mkOut(base, [], 'unsure', 'Which cable?', o.slice(0, 6)); }
  if (on(['J2']) && /\bshoulder\s?rig\b/i.test(text) && out.mark === 'exact') { const o = Object.keys(M.items).filter(n => /shoulder\x20rig/i.test(n)); if (o.length > 1 && !/smallrig|tilta|vct|basic|light/i.test(text)) { const r2 = mkOut(base, out.items, 'swap', 'Not matched: shoulder rig. Which shoulder rig? Pick one', o); r2.missing = ['shoulder rig']; return r2; } }
  if (on(['J1', 'J2']) && /\bwireless\s+(video\s+)?t{1,2}ransmitter|\bwireless\s+(video\s+)?rec|\bt{1,2}ransmitter\s+(and|&)\s+rec/i.test(text)) { const o = ['Accsoon CineView HDMI Transmitter', 'Accsoon CineView SDI Transmitter'].filter(n => M.items[n]); return mkOut(base, [], 'unsure', 'Which transmitter?', o); }
  if (on(['J1', 'J2']) && /\b(floor|director['’]?s?['’]?|client['’]?s?)\s+monitors?\b/i.test(text)) { const o = ['Seetec ATEM 16in Floor Monitor', 'SWIT FM215 HDR Quad Monitor', 'Seetec FV 22in Floor Monitor', 'SWIT K21-C Production Monitor'].filter(n => M.items[n]); return mkOut(base, [], 'unsure', 'Which monitor?', o); }
  if (on(['J3', 'J4']) && /\bhaze\b/i.test(text) && !/\b\d{3,4}\s?w\b|oil|water/i.test(text)) { const o = Object.keys(M.items).filter(n => /haze\x20machine|smoke\x20machine/i.test(n)); return mkOut(base, [], 'unsure', 'Which haze machine?', o); }
  if (on(['J1']) && /\bdiopters?\b/i.test(text) && /\+\s?[3-8]\b/.test(text) && M.items['Close-up Diopter Set']) return mkOut(base, [{ name: 'Close-up Diopter Set', q: q0, role: 'main', charged: true }], 'swap', 'Closest we have: our Close-up set goes up to +8 (the Diopter Set stops at +2)', ['Close-up Diopter Set', 'Diopter Set', 'Split Diopter Set'].filter(n => M.items[n]));
    if (on(['spec']) && out.items.length === 1 && out.items[0].charged && M.items[out.items[0].name] && M.items[out.items[0].name].kind === 'item' && out.items[0].q > (M.items[out.items[0].name].max || 1)) {   // not enough of this one: a sibling of the same family covers the rest
    const n0 = out.items[0].name, mx = M.items[n0].max || 1, fw = words(n0).slice(0, 2).join(' ');
    const tube = x => /pavotube/i.test(x) ? (x.match(/\b(6|15|30)[a-z]?\b/i) || [])[1] : '';   // a 30 tube is never topped up with a 15 tube
    const sib = Object.values(M.items).find(it => it.name !== n0 && it.sec === M.items[n0].sec && words(it.name).slice(0, 2).join(' ') === fw && (it.max || 1) >= out.items[0].q - mx && tube(it.name) === tube(n0));
    if (sib && !/Adapter|Cart|Softbox/.test(n0)) { out.items = [{ name: n0, q: mx, role: 'main', charged: true }, { name: sib.name, q: out.items[0].q - mx, role: 'main', charged: true }]; out.mark = 'swap'; out.why = 'We have ' + mx + ' of the ' + n0 + ': the rest is the ' + sib.name; }
  }
  if (on(['J3']) && sz && out.items.length === 1 && /black\s?backing|butterfly|silk/i.test(text)) { const have_ = (out.items[0].name.match(/^(\d+)x\d+/) || [])[1]; const want_ = +sz.split(/x/i)[0]; if (have_ && +have_ !== want_ && !M.items[sz.toLowerCase() + ' Blackbacking'] && !M.items[sz.toLowerCase() + ' Butterfly']) { const o = Object.keys(M.items).filter(n => /^\d+x\d+\x20(Blackbacking|Butterfly)$/.test(n)).sort((a, b) => Math.abs(parseInt(a) - want_) - Math.abs(parseInt(b) - want_)).slice(0, 4); return mkOut(base, [], 'unsure', 'We do not have that size: pick the closest', o); } }
  { const zr = text.match(/\b(\d{2,3})\s?-\s?(\d{2,3})\s?mm\b/i); if (zr && out.mark === 'exact' && out.items.length && !out.items[0].name.includes(zr[1] + '-' + zr[2])) { const o = Object.keys(M.items).filter(n => /zoom\x20set$/i.test(n)).sort((a, b) => /^Sigma/.test(b) - /^Sigma/.test(a)); if (o.length) return mkOut(base, [], 'unsure', 'Which zoom? Our zooms come as sets', o.slice(0, 4)); } }
  if (out.items.length && /\bzooms?\b/i.test(text) && /\bPrime Set$/.test(out.items[0].name) && !/prime/i.test(text)) { const o = Object.keys(M.items).filter(n => /zoom\x20set$/i.test(n)); return mkOut(base, [], 'unsure', 'Which zoom set?', o.slice(0, 4)); }
  { const k = text.match(/\b(\d{1,2})k\b/i), k2 = out.items.length && out.items[0].name.match(/\b(\d{1,2})K\b/); if (k && k2 && k[1] !== k2[1] && out.mark === 'exact') { out.mark = 'swap'; out.why = 'Asked for ' + k[1] + 'K: ours is the ' + out.items[0].name; } }
  if (/\b(?:with|w\/)\s+junior\s+boom\s?arm/i.test(text) && out.items.length && out.items[0].charged && M.items['Junior Boom Arm']) out.items.push({ name: 'Junior Boom Arm', q: out.items[0].q, role: 'addon', charged: true });
  // sharing only a brand is not a match: Sony headphones are not an FX6, a Sennheiser lapel is not the MKH 416
  if (out.items.length && (out.mark === 'swap' || out.mark === 'exact') && M.items[out.items[0].name] && /^(CAMERAS|SOUND.*)$/.test(M.items[out.items[0].name].sec)) {
    const nm = words(out.items[0].name), sh = words(text).filter(w => nm.includes(w) && !MAKERS.has(w) && !GENERIC.has(w) && !/^(technica|audio)$/.test(w)), cam = M.items[out.items[0].name].sec === 'CAMERAS';
    if (!sh.length && !(cam ? /\b(cam|cams|cameras?|body|bodies|cinema|fx\d+|a7\w*|a1|fx|venice|burano|alexa|amira|mini\s?lf|red|komodo|raptor|ursa|pocket|bmpcc|pyxis|c\d{2,3}|r5\w*|s1h|s5\w*|gh\d)\b/i : /\b(shotgun|boom|mic|mics|microphones?|radios?|walkies?|recorder|timecode|pole|speaker|pa)\b/i).test(text)) return mkOut(base, [], 'unsure', 'Not on our list', []);
  }
  // "full kit": prefer the Full Kit over the bare body
  if (on(['spec']) && out.items.length && /\bfull\s+(kit|package|set)\b|\bcomplete\s+(kit|package)\b/i.test(text) && !/ Full Kit$/.test(out.items[0].name) && M.items[out.items[0].name + ' Full Kit']) { const n = out.items[0].name + ' Full Kit'; out.items[0].name = n; out.name = n; out.options = [n].concat(out.options.filter(o => o !== n)); }
  if (on(['spec']) && /\bgrip\s?heads?\b/i.test(text) && !/c[\s-]?stand/i.test(text)) { const g = mkOut(base, [], 'unsure', 'Grip heads come with our C-stands', ['C-stand'].filter(n => M.items[n])); return g; }
  // exact means same brand AND model: a model word the item does not have makes it a swap
  if (on(['spec']) && out.mark === 'exact' && out.items.length === 1) out = exactCheck(M, text, out);
  if (out.mark === 'exact' && out.items.length) { const lb = words(text).filter(w => MAKERS.has(w)), mw = new Set(words(out.items[0].name));   // "Nanlux 500C" answered with our Nanlite is not the same item
    if (lb.length && MAKERS.has(words(out.items[0].name)[0]) && !lb.some(b => mw.has(b))) out = Object.assign({}, out, { mark: 'swap', why: 'Closest we have (different brand: we carry ' + out.items[0].name + ')' }); }
  if (on(['spec']) && out.mark === 'unsure' && !out.options.length && !out.items.length && looksLikeName(M, body)) return mkOut(base, [], 'skipped', 'Name or job title (not gear)', []);
  if (on(['spec']) && (out.mark === 'exact' || out.mark === 'swap') && out.items.length) { const miss = missingParts(M, text, out); if (miss.length) { out.missing = miss; out.why = ('Not matched: ' + miss.join(', ') + (out.why ? '. ' + out.why : '')); if (out.mark === 'exact') out.mark = 'swap'; } }
  return out;
}
// a part of the line that no item covers ("with teleprompter", "and a banana") is shown, and the line is never Exact
const PART_OK = new Set('a an the of for all complete accessories accessorie accessory full kit set package case cases bag bags cable cables charger chargers batteries battery etc standard basic everything necessary needed required other others each per day days rental please pls included incl including and with w plus or our your their its on in at to as is are be it this that these those any some normal regular usual arm arms grip head knuckle leg legs base wheel wheels handle handles riser'.split(' '));
const PART_SYN = { polarizer: 'cpl', gel: 'diffusion', gels: 'diffusion' };
function missingParts(M, text, out) {
  const m = text.replace(/\(.*?\)/g, ' ').match(/\b(?:with|w\/|plus|incl\.?|including|c\/w)\b|\s\+\s|\band\b|,|\s&\s/i); if (!m) return [];
  const tail = text.replace(/\(.*?\)/g, ' ').slice(m.index);
  const have_ = new Set(); out.items.forEach(i => { words(i.name).forEach(w => have_.add(w)); words((M.items[i.name] || {}).inc || '').forEach(w => have_.add(w)); });
  const stem = w => w.replace(/e?s$/, ''), known = w => have_.has(w) || [...have_].some(h => stem(h) === stem(w));
  const miss = [];
  for (const w0 of words(tail)) { const w = PART_SYN[w0] || w0; if (PART_SYN[w0] && known(w)) continue; if (PART_OK.has(w) || /^\d/.test(w) || w.length < 3 || known(w) || GENERIC.has(w)) continue; if (!miss.includes(w)) miss.push(w); }
  return miss;
}
// brand + model must both be in the item name; a bare brand or a different model is never Exact
function exactCheck(M, text, out) {
  const brands = brandsOf(M), item = new Set(words(out.name)), lw = words(text.replace(/\(.*?\)/g, ' ')).filter(w => !GENERIC.has(w));
  const need = new Set();
  lw.forEach((w, i) => {
    if (/^\d+(mm|cm|ft|m|in|kva|w|v|kw|k)$/.test(w) || /^\d+x\d+$/.test(w) || !/\d/.test(w) || !/[a-z]/.test(w)) return;
    if (/^(4k|6k|8k|2k)$/.test(w)) return; need.add(w);
  });
  lw.forEach((w, i) => { if (brands.has(w)) { for (let j = i + 1; j < lw.length; j++) { const n = lw[j]; if (/^\d+$/.test(n) || GENERIC.has(n) || BRAND_SKIP.has(n)) continue; if (/^[a-z]{3,}$/.test(n) && !brands.has(n)) need.add(n); break; } } });
  // a generic name that fits a whole family ("shoulder rig", "extension cables", "Nanlite parabolic softbox") is never Exact
  const dw = lw.filter(w => !brands.has(w) && !BRAND_SKIP.has(w) && !/^\d+$/.test(w)), extra = words(out.name).filter(w => !GENERIC.has(w) && !BRAND_SKIP.has(w) && !lw.includes(w));
  if (dw.length && extra.length) {
    const fam = Object.values(M.items).filter(it => it.kind !== 'crew' && it.name !== out.name && dw.every(w => words(it.name).includes(w)));
    if (fam.length) return Object.assign({}, out, { mark: 'unsure', why: 'Which one? We carry several', items: out.items.map(i => Object.assign({}, i, { charged: false })), options: [out.name].concat(fam.map(f => f.name)).slice(0, 5) });
  }
  const miss = [...need].filter(w => !item.has(w) && !item.has(w.replace(/s$/, '')));
  if (miss.length) return Object.assign({}, out, { mark: 'swap', why: 'Closest we have (not the same model)', items: out.items.map(i => Object.assign({}, i, { charged: true })) });
  return out;
}

// the whole list: what is already included with a kit is not charged twice
const INCLUDED_RULES = [
  ['batteries', ['spec'], /\bbatter(y|ies)\b/i, /v[\s-]?mount|np-?f|\baa\b|gold|b-?mount|\b\d{2,3}\s?wh\b/i, M => 'camera kit', 'camera batteries'],
  ['camera v-mount', ['spec'], /(?=.*v[\s-]?mount)(?=.*\b(for|on|of)\s+(the\s+|our\s+|each\s+)?(camera|cameras|cam)\b)/i, /light|nanlite|nanlux|\bled\b|aputure|amaran|monitor|pavo|tube/i, 'camera kit'],
  ['top monitor', ['spec'], /\b(top|overhead|onboard|on[\s-]camera|small\s+hd)\b.*\bmonitor|\bmonitor\b.*\b(top|overhead|onboard)\b/i, null, 'camera kit'],
  ['follow focus', ['spec'], /follow\s?focus/i, /wireless|motor|nucleus|auto|lens\s?control/i, 'camera kit'],
  ['grip head', ['spec'], /\bgrip\s?heads?\b/i, null, /^(Baby )?C-stand$/],
  ['vnd/cpl', ['spec'], /\b(variable\s?nd|vnd|vari\s?nd|polari[sz]er|cpl)\b/i, null, /^Tilta Mirage Mattebox Full Kit$/],
  ['tracks', ['J1', 'J2'], /\b(straight|curve[d]?|half)?\s*tracks?\b|\brails?\b/i, null, /^(Doorway Dolly|Movmax "Dana" Dolly)$/],
];
function includeCheck(M, outs) {
  const isCamKit = n => M.items[n] && /^CAMERAS?$/.test(M.items[n].sec) && / Full Kit$/.test(n);
  const chargedMains = () => { const s = new Set(); outs.forEach(o => o && o.items.forEach(i => { if (i.charged && i.role !== 'included') s.add(i.name); })); return s; };
  const used = {};   // one top monitor and one manual follow focus come with EACH camera kit: the rest are charged
  const perKit = (o, id, kit) => {
    if (id !== 'top monitor' && id !== 'follow focus') return true;
    const cap = outs.reduce((a, x) => a + (x ? x.items.filter(i => i.charged && i.role !== 'included' && isCamKit(i.name)).reduce((n, i) => n + i.q, 0) : 0), 0) - (used[id] || 0), want = o.q || 1;
    if (want <= cap) { used[id] = (used[id] || 0) + want; return true; }
    const free = Math.max(0, cap), left = want - free; used[id] = (used[id] || 0) + free;
    if (!o.items.length) return free > 0;
    o.items[0] = Object.assign({}, o.items[0], { q: left }); o.q = left;
    o.why = (free ? free + ' of ' + want + ' comes with the ' + kit + ' at no charge, ' + left + ' more added' : 'The one with the ' + kit + ' is already counted: this one is extra') + (o.why ? '. ' + o.why : '');
    if (o.mark === 'exact') o.mark = 'swap'; return false;
  };
  const inc = (o, kit, why) => { o.items = o.items.length ? o.items.map(i => Object.assign({}, i, { role: 'included', charged: false, incWith: kit })) : [{ name: null, q: o.q, role: 'included', charged: false, incWith: kit }]; o.mark = 'included'; o.includedWith = kit; o.why = 'Included with ' + kit + ': no extra charge'; o.options = o.options || []; return o; };
  // pass 0: full, half and quarter apple boxes on separate lines are the same sets (one Apple Box Set holds all three)
  const abx = outs.filter(o => o && o.items.length === 1 && o.items[0].name === 'Apple Box Set' && o.items[0].charged && /\b(full|half|quarter|pancake)\b/i.test(o.raw));
  const whole = o => ['full', 'half', 'quarter'].every(z => new RegExp(z, 'i').test(o.raw));   // a line naming all three is a set of its own (Unit 1, Unit 2)
  if (abx.length > 1 && !abx.some(whole)) { const q = Math.max(...abx.map(o => o.items[0].q)); abx[0].items[0].q = q; abx[0].q = q; abx[0].why = 'Full, half and quarter come in each set: ' + q + ' sets'; abx.slice(1).forEach(o => inc(o, 'Apple Box Set')); }
  // pass 1: lens lines (single Canon FD lenses) sharing one set
  const lensOf = (o) => o && o.items.length === 1 && /\b\d{2,3}\s?mm\b|\b1\/\d\b/i.test(o.raw) && /Set$/.test(o.items[0].name) && o.items[0].charged;
  const seen = new Map(); outs.forEach((o, i) => { if (!o || lensOf(o)) return; o.items.forEach(x => { if (x.charged) seen.set(x.name, i); }); });
  outs.forEach((o, i) => { if (!lensOf(o)) return; const n = o.items[0].name; if (seen.has(n)) inc(o, n); else seen.set(n, i); });
  // a list of focal lengths under one lens set ("New FD Set: 15mm, 17mm, 20mm") is that set
  { const set = [...chargedMains()].find(n => /Prime\x20Set$/.test(n)); if (set) outs.forEach(o => { if (o && !o.items.length && /^A focal length/.test(o.why || '')) inc(o, set); }); }
  // pass 2: named parts
  for (const o of outs) {
    if (!o || o.mark === 'included' || o.mark === 'prod' || o.mark === 'cons' || o.mark === 'skipped') continue;
    for (const [id, from, re, not, kitSpec] of INCLUDED_RULES) {
      if (opt0 && opt0.hold && from.every(f => f === opt0.hold)) continue;
      const own = tidy(o.raw).replace(/\s(?:w\/|with|c\/w|complete)\s.*$/i, '');   // "FX3 with batteries and tripod" is a camera, not batteries
      if (!re.test(own) || (not && not.test(o.raw)) || o.items.some(i => isCamKit(i.name))) continue;
      if (id === 'batteries' && NO_ITEM.test(own)) continue;
      if (kitSpec instanceof RegExp && o.items.some(i => kitSpec.test(i.name) && words(i.name).some(w => words(o.raw).includes(w)))) continue;   // this line IS the kit ("C Stand with grip head")
      const mains = [...chargedMains()]; let kit = null;
      if (kitSpec === 'camera kit') kit = mains.find(isCamKit); else if (kitSpec instanceof RegExp) kit = mains.find(n => kitSpec.test(n)); else if (typeof kitSpec === 'function') kit = mains.find(isCamKit);
      if (kit) { if (perKit(o, id, kit)) { if (id === 'tracks') o.items = []; inc(o, kit); } break; }
    }
  }
  // pass 3: an item that appears in another kit's "What's included"
  const kits = [...chargedMains()].filter(n => M.items[n] && M.items[n].inc);
  for (const o of outs) {
    if (!o || o.items.length !== 1 || !o.items[0].charged || o.items[0].role === 'included') continue;
    const x = o.items[0].name, dw = words(x).filter(w => !GENERIC.has(w) && !brandsOf(M).has(w) && !BRAND_SKIP.has(w));
    if (!dw.length || dw.some(w => /^\d+$/.test(w))) continue;
    // a part is free only if the kit's list names it (all its distinctive words), the kit is the bigger rental, and one weak word (a size like "8ft") never decides it
    const k = kits.find(n => n !== x && dw.every(w => words(M.items[n].inc).includes(w)) && (dw.length > 1 || words(x).length <= 2) && planRate(M, n) >= planRate(M, x));
    if (k) inc(o, k);
  }
  return outs;
}
const planRate = (M, n) => (M.items[n] && M.items[n].opts && M.items[n].opts[0] && M.items[n].opts[0].p) || 0;
let opt0 = null;
// planList(M, lines, {learned, hold}) -> one result per line: {raw,q,mark,name,why,options,items:[{name,q,role:'main'|'addon'|'included',charged}],ask?,check?}
// a sheet written "qty | item | notes": the item is read like a normal line, the notes column is not matched as gear;
// a row with no quantity whose notes hold counted items ("Cloth | 5x 20x20 Ultrabounce, 1x 12x12 Silk") becomes one line per item
function expandRows(lines) {
  return lines.flatMap(l => {
    const raw = String(l);
    { const ab = raw.match(/^(.*?)\s*(?:,|\bwith\b|\bw\/|\band\b|&|\+)\s*((?:\d+\s*(?:x|sets?)?\s*)?apple\s?box.*)$/i);   // "1 set survival kit with cucoloris and apple boxes (full, half, quarter)": two items
      if (ab && ab[1].trim() && /[a-z]{3}/i.test(ab[1]) && !/apple/i.test(ab[1]) && !/\|/.test(raw)) return [ab[1].trim(), (/^\d/.test(ab[2]) ? '' : (raw.match(/^\s*(\d{1,3})\b/) || [, '1'])[1] + ' x ') + ab[2].trim()]; }
    if (!/\|/.test(raw)) return [raw];
    const c = raw.split('|').map(x => x.trim()), qi = c.findIndex(x => x), q = /^\d{1,3}$/.test(c[0]) ? c[0] : '';
    const name = c.slice(q ? 1 : 0).find(x => x);
    if (!name) return [raw];
    if (!q) {
      const notes = c.slice(c.indexOf(name) + 1).join(' ').trim();
      if (/^\d+\s*x\s/i.test(notes) && /^(cloths?|fabrics?|flags?|frames?|silks?|diffusion)$/i.test(name)) return notes.split(/,\s*(?=\d+\s*x\b)/).map(x => x.trim()).filter(Boolean);
      return [raw];
    }
    return [q + ' x ' + name];
  });
}
// "Exact match" only when brand, model and mount agree; a number in the line that was not used asks for a quick check
const PL_SETS = ['DZOFilm Arles Prime Set', 'NISI Athena Prime Set', 'DZOFilm Vespid Prime Set'];
const LENS_BRANDS = ['arri', 'zeiss', 'cooke', 'angenieux', 'fujinon', 'leica', 'panasonic', 'canon', 'sony', 'sigma', 'blackmagic', 'dji', 'nikon', 'samyang', 'tokina', 'tamron', 'nisi', 'dzofilm', 'vaxis', 'tilta', 'sachtler', 'aputure', 'nanlite', 'nanlux'];
const NUM_UNIT = /^\s*(?:lbs?|kg|g|ft|feet|foot|inch|inches|in|mm|cm|m|k|w|wh|kw|kva|v|a|amps?|hz|fps|x|°|%|th|st|nd|rd)\b/i;
function guardExact(M, o, rawLine) {
  if (!o || o.mark !== 'exact' || !o.items || !o.items.length || o.learned) return o;
  const main = o.items[0].name; if (!main || !M.items[main]) return o;
  const nm = main.toLowerCase(), line = String(rawLine || o.raw || '').toLowerCase();
  // mount: a PL line is not answered with an EF / FD lens
  if (/\b(?:l?pl)\b/.test(line) && /^(sigma|canon|samyang|lomography|nikon)\b/.test(nm) && !/\bpl\b/.test(nm)) {
    const opts = PL_SETS.filter(n => M.items[n]).concat([main]);
    return Object.assign(o, { mark: 'unsure', why: 'PL mount asked. This one is EF: pick the closest we have', options: opts.slice(0, 4) });
  }
  // mount: an EF / E / RF line is not an exact match for a PL-only prime set
  if (/\b(?:ef|e[\s-]?mount|rf|fd|nikon\s?f)\b/.test(line) && PL_SETS.includes(main))
    return Object.assign(o, { mark: 'swap', why: 'Not an exact match: you asked for an ' + (line.match(/\b(ef|e[\s-]?mount|rf|fd|nikon\s?f)\b/) || [])[1].toUpperCase() + ' mount and this set is PL. Pick the closest we have', options: PL_SETS.filter(n => M.items[n]).concat(['Sigma Art Prime Set'].filter(n => M.items[n])).slice(0, 4) });
  // brand: a maker typed in the line that the chosen item does not carry
  const typed = LENS_BRANDS.filter(b => new RegExp('(?<![a-z])' + b + '(?![a-z])').test(line));
  const wrong = typed.filter(b => !nm.includes(b) && !(b === 'dji' && /ronin/.test(nm)));
  if (typed.length && wrong.length && typed.every(b => wrong.includes(b))) return Object.assign(o, { mark: 'swap', why: 'Closest we have (different brand from your line)' });
  // numbers in the line that were not used for the quantity or the model
  const used = new Set((main.match(/\d+/g) || []).concat(String(o.q || 1)));
  const left = []; const re = /(?<![\w.#\/-])(\d{1,4})(?![\w.\/-])/g; let m;
  while ((m = re.exec(line))) {
    if (used.has(m[1])) continue;
    if (NUM_UNIT.test(line.slice(m.index + m[1].length))) continue;
    if (/(?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?\s*$/.test(line.slice(0, m.index))) continue;
    left.push(m[1]);
  }
  if (left.length) o.why = (o.why ? o.why + '. ' : '') + 'Check quantity: your line also says ' + left.join(', ');
  return o;
}
function planList(M, lines, { learned = {}, hold = null } = {}) {
  ITEM_TEXT = Object.keys(M.items).join('\n').toLowerCase(); ITEM_NAMES = ITEM_TEXT.split('\n');
  const opt = { hold }; opt0 = opt; const ctx = { opt, learned };
  // every item typed becomes its own result; src = which pasted line it came from
  const pre = lines.map(fillers);
  const use = pre.flatMap((p, src) => expandRows([p.t]).flatMap(x => splitItems(M, x, ctx)).map(t => ({ t, src })));
  const per = {}; for (const u of use) per[u.src] = (per[u.src] || 0) + 1;
  const outs = use.map(({ t, src }) => {
    const c = leadCount(t), o = planOne(M, c, ctx); if (!o) return o;
    if (!/\|/.test(t) && !String(t).startsWith(PROD_MARK)) {
      o.raw = String(t).replace(/^\s*[-*•·–]+\s*/, '').trim(); if (o.items.length || o.options.length) o.key = normPhrase(c);   // the whole line, the way the client typed it
      if (per[src] === 1 && !String(lines[src]).startsWith(PROD_MARK)) o.raw = String(lines[src]).replace(/^\s*[-*•·–]+\s*/, '').trim() || o.raw;
    }
    if (pre[src].note && (o.items.length || o.options.length)) o.why = (o.why ? o.why + '. ' : '') + pre[src].note;
    Object.defineProperty(o, 'src', { value: src, enumerable: false }); return guardExact(M, piecesToSets(M, o, t), t);
  });
  includeCheck(M, outs); opt0 = null; return outs;
}

const MONTHS = ['jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec'];
const iso = (y, m, d) => y + '-' + String(m + 1).padStart(2, '0') + '-' + String(d).padStart(2, '0');
// shoot dates: "January 6 or 7", "Jan 6-7", "Dec 13", "12/20", "bukas" (tomorrow). today = 'YYYY-MM-DD' (Manila)
function readDates(text, today) {
  const t = String(text || ''); const [ty, tm, td] = today.split('-').map(Number);
  const yearFor = (m, d) => { const y = ty; return iso(y, m, d) < today ? y + 1 : y; };
  let m = t.match(/\b(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?\s+(\d{1,2})(?:\s*(?:-|–|to|and|&|or|\/)\s*(?:(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?\s+)?(\d{1,2}))?(?:,?\s*(20\d\d))?/i);
  if (m) {
    const mo = MONTHS.indexOf(m[1].toLowerCase().slice(0, 3)), d1 = +m[2], mo2 = m[3] ? MONTHS.indexOf(m[3].toLowerCase().slice(0, 3)) : mo, d2 = m[4] ? +m[4] : d1;
    const y = m[5] ? +m[5] : yearFor(mo, d1), y2 = mo2 < mo ? y + 1 : y;
    const or = /\bor\b|\//.test(m[0].slice(m[1].length + m[2].length + 1, m[0].length - (m[4] || '').length));
    if (or) return { start: iso(y, mo, d1), end: iso(y, mo, d1), days: 1, flag: 'The client gave a choice of dates (' + m[0].trim() + '). Using the first one: check it.' };
    const s = iso(y, mo, d1), e = iso(y2, mo2, d2);
    if (e < s) return { start: s, end: s, days: 1, flag: 'Check the dates: ' + m[0].trim() };
    const days = Math.round((Date.parse(e) - Date.parse(s)) / 864e5) + 1;
    return { start: s, end: e, days, flag: days > 1 ? days + ' shoot days read from "' + m[0].trim() + '": check the days.' : '' };
  }
  if (m = t.match(/\b(0?[1-9]|1[0-2])\/(0?[1-9]|[12]\d|3[01])(?:\/(\d{2,4}))?\b/)) {
    const mo = +m[1] - 1, d = +m[2], y = m[3] ? (m[3].length === 2 ? 2000 + +m[3] : +m[3]) : yearFor(mo, d);
    return { start: iso(y, mo, d), end: iso(y, mo, d), days: 1, flag: 'Read ' + m[0] + ' as month/day: check it.' };
  }
  if (/\bbukas\b|\btomorrow\b/i.test(t)) { const d = new Date(Date.parse(today) + 864e5).toISOString().slice(0, 10); return { start: d, end: d, days: 1, flag: 'Read "tomorrow" as ' + d + '.' }; }
  return null;
}

function readMessage(M, text, { learned = {}, today, clients = [] } = {}) {
  const t = String(text || '').slice(0, 20000);
  const skippedLines = [], parts = new Map();
  const rows = M.parseRows(prep(t, skippedLines, parts)).map(r => rowOut(M, r, learned, parts)).filter(Boolean);
  M.skippedLines().forEach(raw => skippedLines.push({ raw: String(raw).trim(), why: 'Looks like a note, date or greeting' }));
  const lines = rows.filter(r => r.mark !== 'crew');
  const project = ((t.match(/^\s*(?:project(?:\s*(?:title|name))?|title)\s*[:\-]\s*(.+)$/im) || [])[1] || '').trim().slice(0, 120);
  const prod = ((t.match(/^\s*(?:production|client|company|agency)\s*[:\-]\s*(.+)$/im) || [])[1] || '').trim();
  let client = null;
  const low = (prod + '\n' + t.slice(0, 600)).toLowerCase();
  for (const c of clients) { const ns = [c.name].concat(c.aliases || []).filter(n => n && n.length >= 3); if (ns.some(n => new RegExp('\\b' + n.toLowerCase().replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '\\b').test(low))) { client = c.name; break; } }
  return { lines, crewAsked: rows.filter(r => r.mark === 'crew').map(r => r.raw), skipped: skippedLines.length, skippedLines: skippedLines.slice(0, 100), project, client: client || prod || '', clientKnown: !!client, dates: today ? readDates(t, today) : null };
}

// crew suggested from the gear (same rules as the website's "with crew" estimate)
function suggestCrew(M, lines, away) {
  const cart = lines.filter(l => l.name && M.items[l.name] && l.mark !== 'unsure').map(l => ({ n: l.name, q: l.q }));   // guesses don't add crew
  const R = M.computeCrew(cart, 'crew', away).map(r => ({ role: r.n, q: r.q, why: r.why }));
  // Marvin sends fewer grips than the website estimate (jobs 315, 316, 321): 1 for one big light, 2 for more
  const has = re => cart.filter(o => re.test(o.n)).reduce((a, o) => a + o.q, 0);
  const big = has(/1200|720|F600Bi/i), mid = has(/Nanlite (500|300)|F22C|FL200R|MixPanel/i);
  const g = R.find(r => r.role === 'Grip / Lighting Technician');
  if (g) { const cap = big >= 2 || (big && mid) ? 2 : 1; if (g.q > cap) { g.q = cap; g.why = cap === 2 ? 'Two grips for this lighting load' : 'One grip for this lighting load'; } }
  const h = R.find(r => /^Head\x20Crew/.test(r.role)), others = R.filter(r => r !== h).reduce((a, r) => a + r.q, 0);
  if (h && h.role !== 'Head Crew' && others + 1 < 10 && M.items['Head Crew']) { h.role = 'Head Crew'; h.why = 'Leads the crew and checks the gear out and back'; }
  return R;
}

// ---------- spreadsheets: a row can hold one item ("2 | FX6 | Arrowhead") or several side by side ("FX6 | | 1 pc | tripod | | 1 pc") ----------
const QTY_CELL = /^\s*(\d{1,3})\s*(pcs?|pc\.?|x|units?|sets?|rolls?|each)?\s*$/i;
const UNIT_CELL = /^(pcs?|pc|set|sets|unit|units|roll|each|qty\.?|unit)$/i;
const NOTE_CELL = /^(arrowhead|source|notes?|for\b|based on|c\/o\b|#$)/i;
const THEIRS = /^(production|prod|c\/o\b|client|from (production|prod|client)|provided by)/i;   // the client brings it
function cellsToLines(cells) {
  const c = cells.map(x => String(x == null ? '' : x).replace(/\s+/g, ' ').trim());
  const out = []; let i = 0;
  while (i < c.length) {
    if (!c[i] || QTY_CELL.test(c[i]) || UNIT_CELL.test(c[i]) || NOTE_CELL.test(c[i]) || THEIRS.test(c[i]) || /^[₱$]?\s?[\d,.]+$/.test(c[i])) { i++; continue; }
    const name = c[i]; let q = 0, k = i - 1;
    while (k >= 0 && !c[k]) k--;
    if (k >= 0 && QTY_CELL.test(c[k]) && !(out.length && out[out.length - 1].qi === k)) q = parseInt(c[k], 10);
    let j = i + 1, theirs = false, qi = -1;
    for (; j < c.length && j <= i + 4; j++) {
      if (!c[j]) continue;
      if (QTY_CELL.test(c[j])) { if (!q) { q = parseInt(c[j], 10); qi = j; } continue; }
      if (UNIT_CELL.test(c[j])) continue;
      if (THEIRS.test(c[j])) { theirs = true; continue; }
      if (NOTE_CELL.test(c[j])) continue;
      break;
    }
    const header = !q && /^[A-Z0-9][A-Z0-9 &\/,.-]{2,}$/.test(name) && name.split(' ').length <= 5;   // CAMERA, GRIP, LENSES AND FILTERS
    if (!header) out.push({ line: (theirs ? PROD_MARK : '') + (q ? q + ' x ' : '') + name, qi });
    i = Math.max(i + 1, qi + 1);
  }
  return out.map(o => o.line);
}
// A sheet with a header row ("Qty. | Equipment | Source"): read by column. Prices, days, units and names of suppliers are not gear.
// When the sheet says who brings what, only Arrowhead's lines are read as ours; the others are listed as skipped.
const H_ITEM = /^(items?|equipments?|gear|description|particulars|equipment\s+list|name)$/i, H_QTY = /^(qty\.?|quantity|quantities|#|no\.?|pcs|count)$/i, H_SRC = /^(source|suppliers?|supplier\s+list|vendor|rental(\s+house)?|from)$/i, H_ANY = /^(units?|notes?|remarks?|days?|d\d|price.*|total|unit\s+price|category|status|dp\s+notes?|tech\s+pa\s+notes?)$/i;
function rowsByHeader(rows) {
  const clean = rows.map(r => r.map(x => String(x == null ? '' : x).replace(/\s+/g, ' ').trim()));
  const heads = clean.map(r => { const q = r.findIndex(x => H_QTY.test(x)); if (q < 0) return null; let i = r.findIndex(x => H_ITEM.test(x)); if (i < 0) i = r.findIndex(x => /^units?$/i.test(x)); return i < 0 || r.filter(x => H_ITEM.test(x) || H_QTY.test(x) || H_SRC.test(x) || H_ANY.test(x)).length < 2 || r.filter(x => H_QTY.test(x)).length > 1 ? null : { q, i, s: r.findIndex(x => H_SRC.test(x)) }; });
  if (!heads.some(Boolean)) return null;
  const ours = /arrow\s?head|\badam\b/i; let own = false, h = null;
  clean.forEach((r, n) => { if (heads[n]) h = heads[n]; else if (h && h.s >= 0 && ours.test(r[h.s] || '')) own = true; });
  h = null; const out = [];
  clean.forEach((r, n) => {
    if (heads[n]) { h = heads[n]; return; } if (!h) return;
    const name = r[h.i] || '', q = (r[h.q] || '').match(/^(\d{1,3})\s*(?:x|pcs?\.?|sets?|units?|each|pairs?|rolls?)?$/i);
    if (!name || !/[a-z]{2}|[a-z]\d|\d[a-z]/i.test(name) || (!q && !r[h.q] && /^[^a-z]+$/.test(name) && !/\d/.test(name))) return;
    const src = h.s >= 0 ? r[h.s] || '' : '', rest = r.filter((x, k) => k !== h.i && k !== h.q);
    const gone = q && +q[1] === 0 || rest.some(x => /^(removed|cancell?ed|not\s+needed|cut)$/i.test(x)), other = own && /[a-z]/i.test(src) && !ours.test(src);
    const prod = rest.some(x => THEIRS.test(x)), k = q && +q[1] > 0 ? +q[1] * (/pair/i.test(r[h.q]) ? 2 : 1) + (/\bsets?\b/i.test(r[h.q]) || r.some(x => /^sets?$/i.test(x)) ? (+q[1] === 1 ? ' set ' : ' sets ') : ' x ') : '', roll = r.some(x => /^rolls?$/i.test(x)) ? ' (roll)' : '';
    out.push((gone || other || prod ? PROD_MARK : '') + k + name + roll + (gone ? ' (removed)' : other ? ' (from ' + src + ')' : ''));
  });
  return out.length >= 2 ? out : null;
}
function csvToLines(csv) {
  const rows = []; let row = [], cur = '', q = false;
  for (let i = 0; i < csv.length && rows.length < 400; i++) {
    const ch = csv[i];
    if (q) { if (ch === '"' && csv[i + 1] === '"') { cur += '"'; i++; } else if (ch === '"') q = false; else cur += ch === '\n' ? ' ' : ch; }
    else if (ch === '"') q = true; else if (ch === ',') { row.push(cur); cur = ''; } else if (ch === '\n' || ch === '\r') { if (ch === '\r' && csv[i + 1] === '\n') i++; row.push(cur); rows.push(row); row = []; cur = ''; } else cur += ch;
  }
  if (cur || row.length) { row.push(cur); rows.push(row); }
  return rowsToLines(rows);
}
// also used by the website for cells copied from Excel or Sheets (paste_web.js)
function rowsToLines(rows) {
  const byHead = rowsByHeader(rows); if (byHead) return byHead.join('\n');
  const lines = rows.filter(r => !r.every(x => /^(item|items|equipment|gear|description|qty\.?|quantity|unit|notes?|source|no\.?|)$/i.test(String(x).trim()))).flatMap(cellsToLines);
  const counted = l => /^\d+\x20x\x20/.test(l.replace(PROD_MARK, ''));
  const withQ = lines.filter(counted).length;
  return (withQ >= lines.length * 0.6 ? lines.filter(counted) : lines).join('\n');   // mostly counted rows: the rest are titles and section names
}

// the paste box: the whole message read with the plan layer (add-ons, Included with, swaps), plus dates, client and skipped lines
function readPlan(M, text, { learned = {}, today, clients = [] } = {}) {
  const t = String(text || '').slice(0, 20000);
  const base = readMessage(M, '', { today, clients });   // shape only
  const skippedLines = [];
  const src = prep(t, skippedLines).split(/\r?\n/).map(l => l.trim()).filter(l => l && !/^[\d\s.,:\/-]+$/.test(l));
  const outs = planList(M, src, { learned });
  const lines = [], crewAsked = [];
  for (const o of outs) {
    if (!o) continue;
    if (o.mark === 'skipped') { skippedLines.push({ raw: o.raw, why: o.why || 'Looks like a note, date or greeting' }); continue; }
    if (o.mark === 'prod') { skippedLines.push({ raw: o.raw, why: 'Marked production / c/o prod' }); continue; }
    if (o.mark === 'crew') { crewAsked.push(o.raw); continue; }
    lines.push(o);
  }
  const m = readMessage(M, t, { learned, today, clients });   // dates, project and client come from the whole message
  return Object.assign(base, { lines, crewAsked, skipped: skippedLines.length, skippedLines: skippedLines.slice(0, 100), project: m.project, client: m.client, clientKnown: m.clientKnown, dates: m.dates });
}


/* ---------- paste a tech req, copy cells from Excel/Sheets, or paste a Google Sheets link ---------- */
const AIURL='https://match.arrowheadcinepoint.com/';/* optional helper, used only for lines the matcher is unsure about. If it is down or out of its daily limit the page works without it */
const PMSG={
  reading:'Reading your sheet...',
  private:"We can't open this sheet. Set it to Anyone with the link can view, or copy the cells and paste them here.",
  wrong:'We can only read Google Sheets links. Copy the cells from your list and paste them here.',
  notlist:"We couldn't find a gear list in that tab. Open the tab with your gear list, copy its link from the address bar and paste it here.",
  big:'That sheet is too big to read here. Copy the cells with your gear list and paste them instead.',
  slow:'Google took too long to answer. Try again, or copy the cells and paste them here.',
  limit:"You've opened a few sheets already. Please wait a few minutes, or copy the cells and paste them here.",
  none:"We couldn't find any gear lines in that. Paste your tech req or gear list, or a Google Sheets link."};
const SHEET_MS=8000,SHEET_BYTES=1048576,SHEET_PER_10MIN=6,MAXPHYS=400;
const CLEAN=/[\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F\u200B-\u200F\u202A-\u202E\u2066-\u2069\uFEFF]/g;
const clean=s=>String(s==null?'':s).replace(CLEAN,'');
let TQ=null,TQLOG=[],RUN=0;/* kept in memory only: the pasted text and the sheet are never saved in the browser */

/* only https://docs.google.com/spreadsheets/d/<id> is ever opened */
function parseSheetUrl(u){let x;try{x=new URL(u)}catch(e){return null}
  if(x.protocol!=='https:'||x.hostname!=='docs.google.com'||x.username||x.password||x.port)return null;
  const m=x.pathname.match(/^\/spreadsheets\/d\/([A-Za-z0-9_-]{20,100})(?:\/|$)/);if(!m)return null;
  const g=(x.hash.match(/[#&]gid=(\d{1,12})(?!\d)/)||x.search.match(/[?&]gid=(\d{1,12})(?!\d)/)||[])[1]||'';
  return {id:m[1],gid:g,url:'https://docs.google.com/spreadsheets/d/'+m[1]+'/edit'+(g?'#gid='+g:'')}}
function sheetLinks(t){const ok=[],bad=[];
  for(let u of (String(t).match(/https?:\/\/[^\s<>"'`]+/gi)||[])){u=u.replace(/[).,;:!?\]]+$/,'');const sp=parseSheetUrl(u);if(sp){sp.raw=u;ok.push(sp)}else bad.push(u)}
  return {ok,bad}}
function sheetBudget(){const now=Date.now();const a=store.get('ah_sheetn',[]).filter(x=>now-x<600000);if(a.length>=SHEET_PER_10MIN)return false;a.push(now);store.set('ah_sheetn',a);return true}
async function readSheet(sp){
  if(!sheetBudget())throw new Error('limit');
  const ctl=new AbortController(),to=setTimeout(()=>ctl.abort(),SHEET_MS);
  try{
    let r;
    try{r=await fetch('https://docs.google.com/spreadsheets/d/'+sp.id+'/gviz/tq?tqx=out:csv'+(sp.gid?'&gid='+sp.gid:''),{redirect:'manual',credentials:'omit',referrerPolicy:'no-referrer',cache:'no-store',signal:ctl.signal})}
    catch(e){throw new Error(e&&e.name==='AbortError'?'slow':'private')}
    if(r.type==='opaqueredirect'||r.status!==200||!/csv|text\/plain/.test(r.headers.get('content-type')||''))throw new Error('private');
    if((+r.headers.get('content-length')||0)>SHEET_BYTES)throw new Error('big');
    let txt='';
    if(r.body&&r.body.getReader){const rd=r.body.getReader(),dec=new TextDecoder();let n=0;
      try{for(;;){const {done,value}=await rd.read();if(done)break;n+=value.length;if(n>SHEET_BYTES){ctl.abort();throw new Error('big')}txt+=dec.decode(value,{stream:true})}}
      catch(e){throw new Error(e&&e.message==='big'?'big':(e&&e.name==='AbortError'?'slow':'private'))}}
    else{txt=await r.text();if(txt.length>SHEET_BYTES)throw new Error('big')}
    return csvToLines(clean(txt))
  }finally{clearTimeout(to)}}

/* cells copied from Excel or Google Sheets arrive tab-separated */
function tsvRows(t){const rows=[];let row=[],cur='',q=false;
  for(let i=0;i<t.length&&rows.length<MAXPHYS;i++){const ch=t[i];
    if(q){if(ch==='"'&&t[i+1]==='"'){cur+='"';i++}else if(ch==='"')q=false;else cur+=ch==='\n'?' ':ch}
    else if(ch==='"'&&cur==='')q=true;
    else if(ch==='\t'){row.push(cur);cur=''}
    else if(ch==='\n'||ch==='\r'){if(ch==='\r'&&t[i+1]==='\n')i++;row.push(cur);rows.push(row);row=[];cur=''}
    else cur+=ch}
  if(cur||row.length){row.push(cur);rows.push(row)}return rows}
function tableLines(t){if(!/\t/.test(t))return null;const rows=tsvRows(t);
  if(!rows.some(r=>r.filter(c=>String(c).trim()).length>=2))return null;
  return rowsToLines(rows)}

/* read all the lines, a few at a time, so nothing falls off the end */
function readAll(M,text){
  const PRODRE=/\b(c\/o\s*(prod\w*|client)|from\s+(the\s+)?(production|prod|client)|(provided|supplied|brought)\s+by\s+(the\s+)?(production|prod|client)|(production|prod|client)\s+(will\s+)?(provide|provides|supply|supplies|bring|brings))\b|\(\s*(prod|production)\s*\)/i;
  const phys=text.replace(/\r/g,'').split('\n').map(l=>{l=clean(l).slice(0,300);return !l.startsWith(PROD_MARK)&&PRODRE.test(l)?PROD_MARK+l:l});
  const over=phys.slice(MAXPHYS).filter(l=>l.trim()),use=phys.slice(0,MAXPHYS);
  const out={lines:[],crewAsked:[],skippedLines:[],over},use2=[];
  for(const l of use){if(!l.trim())continue;if(SKIP_LINE.test(l))out.skippedLines.push({raw:l.trim(),why:'Marked \u201cno\u201d by the client'});else use2.push(l)}
  for(const r of planList(M,use2,{})){   /* the whole list at once: parts that come with a kit are not charged twice */
    if(r.mark==='crew')out.crewAsked.push(r.raw);
    else if(r.mark==='prod')out.skippedLines.push({raw:r.raw,why:r.why||'Marked production / c/o prod'});
    else if(r.mark==='cons')out.skippedLines.push({raw:r.raw,why:'Production item: usually brought by the client'});
    else if(r.mark==='skipped')out.skippedLines.push({raw:r.raw,why:r.why==='Heading'?'Heading':(/not gear/i.test(r.why||'')?r.why:'Not sure this is gear: Arrowhead will check')});
    else out.lines.push(r)}
  return out}
function mkRow(r){
  const its=(r.items||[]).filter(x=>x.name&&ITEMS[x.name]),inc=r.mark==='included';
  const main=!inc&&its[0]&&its[0].role!=='included'?its[0].name:(!inc&&r.name&&ITEMS[r.name]?r.name:null);
  const options=(r.options||[]).filter(n=>ITEMS[n]);
  if(main&&!options.includes(main))options.unshift(main);
  const sel=(r.mark==='exact'||r.mark==='swap')?main:null,q=Math.max(1,Math.min(999,r.q||1));
  const parts=sel?its.slice(1).filter(x=>x.role!=='included').map(x=>({name:x.name,q:x.q,role:x.role,on:true})):[];
  return {raw:clean(r.raw).trim(),q,q0:q,mark:inc?'included':r.mark,why:r.why||'',options:options.slice(0,4),sel,auto:{sel,mark:inc?'included':r.mark,name:main},open:!inc&&!sel&&!!options.length,parts,
    inc:inc?{w:r.includedWith||'',n:its[0]?its[0].name:null}:null}}
const ptag=(rate,q)=>rate?(q>1?`${peso(rate)} each \u00b7 ${peso(rate*q)} total`:`${peso(rate)} per day`):'';
const partQ=(r,p)=>Math.max(1,Math.min(999,Math.ceil(p.q*r.q/(r.q0||1))));
const skipKind=w=>/production/i.test(w)?'prod':/marked .no/i.test(w)?'no':/not sure this is gear|too many lines/i.test(w)?'maybe':'note';
const kindOf=r=>r.inc?'incl':!r.sel?'ask':(r.sel===r.auto.sel&&r.mark==='exact'?'exact':(r.sel===r.auto.sel&&r.mark==='swap'?'close':'chose'));
const KLAB={exact:'Exact match',close:'Closest we have',chose:'Your pick',ask:'Ask Arrowhead',incl:'Included'};
const rateOf=n=>{const it=ITEMS[n];return it&&it.opts&&it.opts[0]?it.opts[0].p:0};
function searchItems(q){const t=q.toLowerCase().split(/[^a-z0-9]+/).filter(Boolean);if(!t.length)return [];
  return Object.values(ITEMS).filter(it=>it.kind!=='crew'&&t.every(w=>it.name.toLowerCase().includes(w))).slice(0,6).map(it=>it.name)}
function setPick(i,n){const r=TQ.rows[i];if(!r||!ITEMS[n])return;r.sel=n;r.open=false;r.touched=true;if(!r.options.includes(n))r.options.unshift(n);r.options=r.options.slice(0,4)}
async function askAI(tq){
  if(!AIURL)return;
  const idx=[];tq.rows.forEach((r,i)=>{if(!r.sel&&!r.inc&&r.mark!=='cons'&&!r.touched&&!r.options.length)idx.push(i)});const take0=idx.slice(0,40);if(!take0.length)return;
  tq.ai=true;drawPaste();
  const names=Object.values(ITEMS).filter(it=>it.kind!=='crew').map(it=>({n:it.name,d:[it.spec,it.inc,it.row&&it.row[2]].filter(Boolean).join('; ').slice(0,110)}));
  const lineOf=i=>{const r=tq.rows[i];return r.raw+(r.options.length?'   [our own guesses: '+r.options.slice(0,3).join(' | ')+']':'')};
  const jobs=[];
  for(let k=0;k<take0.length;k+=20){const take=take0.slice(k,k+20),sent=take.map(i=>tq.rows[i]);
    jobs.push((async()=>{const ctl=new AbortController(),to=setTimeout(()=>ctl.abort(),12000);
      try{const r=await fetch(AIURL,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({lines:take.map(lineOf),names}),signal:ctl.signal});
        if(!r.ok)return;const d=await r.json();if(tq!==TQ)return;
        for(const x of (d&&d.results)||[]){const row=sent[x.i];if(!row||row.touched||row.sel||!Array.isArray(x.matches))continue;
          const ms=x.matches.filter(m=>m&&ITEMS[m.name]);if(!ms.length)continue;
          row.options=[...new Set(ms.map(m=>m.name).concat(row.options))].slice(0,4);row.sel=ms[0].name;row.mark=ms[0].exact?'exact':'swap';
          row.why=String(ms[0].why||'Suggested by our helper').slice(0,120);row.auto={sel:row.sel,mark:row.mark,name:row.sel};row.open=false;row.ai=true}
      }catch(e){}finally{clearTimeout(to)}})())}
  await Promise.all(jobs);tq.ai=false;if(tq===TQ)drawPaste()}


/* ---------- home page: the tech req result you can change ----------
   Loaded only when someone taps the box. It shares the matcher, the sheet reader and the row rules with the gear page,
   so both pages read a list the same way. Nothing here is saved in the browser; "Send to Arrowhead" carries the checked list to the request step for this visit only. */
const LV={t:document.getElementById('tqt'),card:document.getElementById('tqlive'),list:document.getElementById('tql'),grid:document.querySelector('.tqg'),stat:document.getElementById('tqs'),skip:document.getElementById('tqsk')};
let tmr=0,FOCUS=null;
function say(m,err){LV.stat.textContent=m||'';LV.stat.className='pst'+(err?' perr':'');LV.stat.setAttribute('role',err?'alert':'status')}
const drawPaste=()=>draw();

function buildItems(rows){
  const m=parse(rows);for(const k in ITEMS)delete ITEMS[k];
  for(const s of m.sections)for(const b of s.blocks){
    const k=b.kind,h=b.hdr,isP=j=>(k==='matrix'&&j>=2&&j<=5)||(k!=='matrix'&&j===4);
    for(const r of b.rows)if(r.c)for(let j=2;j<=5;j++)if(isP(j)&&/^\d+(\.\d+)?$/.test(r.c[j]))r.c[j]=peso(+r.c[j]);
    for(const r of b.rows){if(r.g||!r.c)continue;const c=r.c,name=c[0];
      const opts=k==='matrix'?[2,3,4,5].map(j=>({l:h[j],p:num(c[j])})):[{l:'',p:num(c[4])}];
      const max=k==='matrix'?1:(k==='std'&&num(c[3])>0?num(c[3]):0);
      ITEMS[name]={name,kind:k,max,opts,sec:s.title,inc:c[1],spec:c[7],op:c[6],ph:null,unit:k==='exp'?'per unit':(k==='crew'?'per person per day':'per day'),hdr:h,row:c}}}}
buildItems(ROWS);

/* read the box: same steps as the gear page, without its dialog */
async function run(raw,sheetOK){
  const seq=++RUN;raw=clean(raw).slice(0,60000);
  if(!raw.trim()){TQ=null;say('');draw();return}
  const L=sheetLinks(raw),other=raw.replace(/https?:\/\/\S+/gi,' ').replace(/\s+/g,' ').trim().length>=3;
  let text=raw,sheet=null,sheetLines='';
  if(L.ok.length){
    if(!sheetOK)return;
    sheet=L.ok[0];say(PMSG.reading);
    try{sheetLines=await readSheet(sheet)}catch(e){if(seq===RUN)say(PMSG[e.message]||PMSG.private,1);return}
    if(seq!==RUN)return;text=raw.replace(sheet.raw,'\n'+sheetLines+'\n')
  }else if(L.bad.length&&!other){if(sheetOK)say(PMSG.wrong,1);return}
  else{const tl=tableLines(raw);if(tl!=null)text=tl}
  const M=makeMatcher(ITEMS),res=readAll(M,text),rows=res.lines.map(mkRow);
  const skipped=res.skippedLines.map(s=>({raw:clean(s.raw).trim(),why:s.why,kind:skipKind(s.why)}));
  for(const l of res.over)skipped.push({raw:l.trim().slice(0,200),why:'Too many lines to match here: Arrowhead will read it',kind:'over'});
  const crew=res.crewAsked.map(c=>clean(c).trim()),useful=rows.some(r=>r.sel);
  if(!rows.length||(sheet&&!useful)){TQ=null;draw();if(sheetOK)say(sheet?PMSG.notlist:PMSG.none,1);else say('');return}
  rows.forEach(r=>r.open=false);
  const nt={orig:raw,sheet:sheet?sheet.url:'',read:sheet?sheetLines:'',rows,skipped,crew,ai:false};
  carry(TQ,nt);TQ=nt;say('');draw();askAI(TQ)}

/* typing again re-reads the list, but keeps the lines the client already changed or removed */
function carry(o,n){if(!o)return;const pool=new Map();
  for(const r of o.rows)if(r.touched||r.q!==r.q0){if(!pool.has(r.raw))pool.set(r.raw,[]);pool.get(r.raw).push(r)}
  n.rows=n.rows.map(r=>{const a=pool.get(r.raw);return a&&a.length?a.shift():r});
  const gone=o.skipped.filter(s=>s.kind==='gone'&&s.row);
  for(const g of gone){const i=n.rows.findIndex(r=>r.raw===g.row.raw);if(i>=0){n.rows.splice(i,1);n.skipped.push(g)}}}

function lineTag(r){const k=kindOf(r),it=r.sel&&ITEMS[r.sel];
  let why=k==='chose'?'You changed this':(k==='ask'&&r.options.length&&/^not sure/i.test(r.why)?'We may not carry this exact item. Pick the closest we have, or leave it for Arrowhead to check.':(r.why||(k==='close'?'Closest item we carry':(k==='ask'?'Not on our list':''))));
  if(it&&it.max&&r.q>it.max)why=(why?why+'. ':'')+'You asked for '+r.q+'. We list '+it.max+', so we add '+it.max+' and note the rest for Arrowhead to confirm.';
  return {k,why}}
const tkH=d=>`<svg class="tk${d!=null?' tkg':''}"${d?` style="--d:${d}ms"`:''} viewBox="0 0 12 12" aria-hidden="true" focusable="false"><path pathLength="1" d="M2.4 6.4l2.4 2.4 4.8-5"/></svg>`;
let SHOWN=false,T0=0;/* see paste_web.js: the tick draws once and survives a quick redraw */
const tkD=(t0,pos)=>{if(!t0||pos>5)return null;const d=Math.round(pos*40-(performance.now()-t0));return d>-200?d:null};
function rowH(r,i,pos){
  if(r.inc)return `<li class="sr lv" data-k="incl"><span class="raw">${esc(r.raw)}</span><span class="nm">Included with ${esc(r.inc.w)}</span><span class="rt">no extra charge</span><span class="tg"><i></i><span>Included. We do not charge it twice.</span></span><span class="ra">${r.inc.n&&ITEMS[r.inc.n]?`<button type="button" class="lnk" data-a="incadd" data-i="${i}">I need extra</button>`:''}<button type="button" class="lnk" data-a="rm" data-i="${i}" aria-label="Remove ${esc(r.raw)}">Remove</button></span></li>`;
  const {k,why}=lineTag(r),it=r.sel&&ITEMS[r.sel],p=r.sel?rateOf(r.sel):0,cnt=it&&it.kind!=='exp'?Math.min(r.q,it.max||r.q):r.q;
  const parts=r.sel&&r.parts.some(x=>x.on)?`<ul class="pp">${r.parts.map((x,j)=>x.on&&ITEMS[x.name]?`<li><span>Also: ${partQ(r,x)} × ${esc(x.name)}</span><button type="button" class="lnk" data-a="rmpart" data-i="${i}" data-j="${j}" aria-label="Remove ${esc(x.name)}">Remove</button></li>`:'').join('')}</ul>`:'';
  const chips=r.options.filter(n=>n!==r.sel).map(n=>`<button type="button" class="alt" data-a="pick" data-i="${i}" data-n="${esc(n)}">${esc(n)}<small>${rateOf(n)?peso(rateOf(n)):''}</small></button>`).join('');
  const panel=r.open?`<div class="pnl">${chips?`<div class="alts"><span class="t5 mut">${k==='ask'?'Closest we have':'Other options'}</span>${chips}</div>`:''}<label class="srch"><span class="t5 mut">Search any item</span><input type="search" data-q="${i}" placeholder="Type an item name" autocomplete="off" enterkeyhint="search"></label><div class="res" id="tqr${i}"></div></div>`:'';
  return `<li class="sr lv" data-k="${k}"><span class="raw">${esc(r.raw)}</span><span class="nm">${r.sel?esc(r.sel):'Arrowhead will check this line'}</span><span class="rt">${p?peso(p*cnt):''}</span><span class="tg"><i></i><span>${k==='exact'?tkH(tkD(T0,pos)):''}${KLAB[k]}${why?' · '+esc(why):''}</span></span>${parts}
  <span class="ra"><span class="qs" role="group" aria-label="Quantity for ${esc(r.raw)}"><button type="button" data-a="dec" data-i="${i}" aria-label="One fewer"${r.q<=1?' disabled':''}>−</button><output>${r.q}</output><button type="button" data-a="inc" data-i="${i}" aria-label="One more"${r.q>=99?' disabled':''}>+</button></span><button type="button" class="lnk" data-a="chg" data-i="${i}" aria-expanded="${!!r.open}">${r.open?'Close':(r.sel?'Change':'Choose')}</button><button type="button" class="lnk" data-a="rm" data-i="${i}" aria-label="Remove ${esc(r.raw)}">Remove</button></span>${panel}</li>`}

function draw(){
  const on=!!(TQ&&TQ.rows.length);LV.card.hidden=!on;LV.grid.classList.toggle('live',on);{const B=document.getElementById('tqb');if(B)B.textContent=on?'Match again':'Match my tech req'}
  const smp=on&&LV.t.dataset.sample==='1';
  {const g=id=>document.getElementById(id);g('tqll').textContent=smp?'Sample result':'Your result';g('tqsn').hidden=!smp;g('tqown').hidden=!smp;g('tqgo').hidden=smp;g('tqhint').hidden=smp;LV.card.classList.toggle('smp',smp)}
  if(!on){SHOWN=false;T0=0;LV.list.innerHTML='';LV.skip.innerHTML='';return}
  if(!SHOWN)T0=performance.now();SHOWN=true;
  const R=TQ.rows,cnt={exact:0,close:0,chose:0,ask:0,incl:0};let tot=0;
  for(const r of R){cnt[kindOf(r)]++;if(r.sel){const it=ITEMS[r.sel];if(it&&it.kind!=='exp')tot+=rateOf(r.sel)*Math.min(r.q,it.max||r.q);for(const p of r.parts)if(p.on&&ITEMS[p.name])tot+=rateOf(p.name)*partQ(r,p)}}
  const bits=[['exact','exact'],['close','closest'],['chose','your picks'],['incl','included'],['ask','need an answer']].filter(a=>cnt[a[0]]).map(a=>cnt[a[0]]+' '+a[1]);
  document.getElementById('tqlc').textContent=R.length+(R.length===1?' line':' lines')+(TQ.ai?' · checking…':'');
  document.getElementById('tqls').textContent=bits.join(', ');
  document.getElementById('tqlt').textContent=peso(tot);
  const rank=r=>kindOf(r)==='ask'?0:kindOf(r)==='incl'?2:1,ord=R.map((r,i)=>i).sort((a,b)=>rank(R[a])-rank(R[b])||a-b);
  LV.list.innerHTML=ord.map((i,pos)=>rowH(R[i],i,pos)).join('');
  const grp=(kinds,title,note,open)=>{const L=TQ.skipped.map((s,i)=>[s,i]).filter(a=>kinds.includes(a[0].kind));if(!L.length)return '';
    return `<details class="pgrp"${open?' open':''}><summary>${title} (${L.length})</summary>${note?`<p class="t5 mut">${note}</p>`:''}${L.map(([s,i])=>`<div class="psk"><span>${esc(s.raw)}<small>${esc(s.why)}</small></span><button type="button" class="lnk" data-a="back" data-i="${i}">${s.kind==='prod'?'Arrowhead supplies this':'Add back'}</button></div>`).join('')}</details>`};
  LV.skip.innerHTML=grp(['prod'],'From production (c/o production)','You said production brings these. We will not add them.',true)+grp(['maybe','over'],'For Arrowhead to check','We could not tell if these are gear. They go to Arrowhead with your request.',true)+grp(['note','no','gone'],'Left out','Notes, dates and greetings. Nothing is deleted: Arrowhead gets these with your request.',false)
    +(TQ.crew.length?`<details class="pgrp"><summary>Crew you asked for (${TQ.crew.length})</summary><p class="t5 mut">Arrowhead assigns crew. We pass these on.</p>${TQ.crew.map(c=>`<div class="psk"><span>${esc(c)}</span></div>`).join('')}</details>`:'');
  if(FOCUS){const f=FOCUS;FOCUS=null;const e=f.q!=null?LV.list.querySelector(`[data-q="${f.q}"]`):LV.list.querySelector(`[data-a="${f.a}"][data-i="${f.i}"]:not([disabled])`)||LV.list.querySelector(`[data-a="chg"][data-i="${f.i}"]`);if(e)e.focus({preventScroll:true})}}

/* taps inside the result */
LV.list.addEventListener('click',e=>{const b=e.target.closest('[data-a]');if(!b||!TQ)return;const i=+b.dataset.i,a=b.dataset.a,r=TQ.rows[i];
  if(a==='chg'){if(!r)return;const o=!r.open;TQ.rows.forEach(x=>x.open=false);r.open=o;FOCUS=o?{q:i}:{a,i};draw()}
  else if(a==='pick'){setPick(i,b.dataset.n);FOCUS={a:'chg',i};draw();say((r&&r.sel?r.sel:'Item')+' chosen')}
  else if(a==='inc'||a==='dec'){if(!r)return;r.q=Math.max(1,Math.min(99,r.q+(a==='inc'?1:-1)));r.touched=true;FOCUS={a,i};draw()}
  else if(a==='rmpart'){const p=r&&r.parts[+b.dataset.j];if(p){p.on=false;draw()}}
  else if(a==='incadd'){if(r&&r.inc&&r.inc.n){r.sel=r.inc.n;r.mark='exact';r.auto={sel:r.sel,mark:'exact',name:r.sel};r.inc=null;r.options=[r.sel];r.touched=true;draw()}}
  else if(a==='rm'){if(!r)return;TQ.rows.splice(i,1);TQ.skipped.push({raw:r.raw,why:'Removed by you',kind:'gone',row:r});say('Removed. You can add it back under Left out.');draw()}});
LV.skip.addEventListener('click',e=>{const b=e.target.closest('[data-a=back]');if(!b||!TQ)return;const i=+b.dataset.i,s=TQ.skipped[i];if(!s)return;TQ.skipped.splice(i,1);
  if(s.row){s.row.touched=true;TQ.rows.push(s.row)}
  else{const M=makeMatcher(ITEMS),t=s.raw.replace(/^[\s\-*•·]*\(?\s*(x\s*no|no|none|wala)\s*\)\s*/i,'');let o=null;try{o=readLine(M,t,{})}catch(x){}
    const row=o?mkRow(o):mkRow({raw:t,q:1,mark:'unsure',name:null,why:'Not on our list',options:[]});row.raw=clean(s.raw).trim();row.touched=true;TQ.rows.push(row)}
  draw()});
LV.list.addEventListener('input',e=>{const t=e.target;if(!TQ||t.dataset.q==null)return;const i=+t.dataset.q,box=document.getElementById('tqr'+i);
  box.innerHTML=searchItems(t.value).map(n=>`<button type="button" class="alt" data-a="pick" data-i="${i}" data-n="${esc(n)}">${esc(n)}<small>${rateOf(n)?peso(rateOf(n)):''}</small></button>`).join('')||(t.value.trim()?'<span class="t5 mut">Nothing like that on our list. Arrowhead can still look for it.</span>':'')});

/* manual matching only: typing or pasting never matches; clearing the box clears the result */
LV.t.addEventListener('input',()=>{if(!LV.t.value.trim()||LV.t.dataset.sample){delete LV.t.dataset.sample;run('',false)}});
document.getElementById('tqown').addEventListener('click',()=>{location.href='gear.html#paste'});

/* hand the checked list to the request step (this visit only) */
function snap(){return {orig:TQ.orig,sheet:TQ.sheet,read:TQ.read,
  rows:TQ.rows.map(r=>({raw:r.raw,q:r.q,q0:r.q0,mark:r.mark,why:r.why,options:r.options,sel:r.sel,auto:r.auto,touched:r.touched,parts:r.parts,inc:r.inc})),
  skipped:TQ.skipped.map(s=>({raw:s.raw,why:s.why,kind:s.kind})),crew:TQ.crew}}
function send(){if(!TQ||!TQ.rows.length){say('Paste your tech req first, or a Google Sheets link.',1);LV.t.focus();return}
  try{sessionStorage.setItem('tq_state',JSON.stringify(snap()))}catch(x){say('Your browser would not carry the list over. Open Gear and rates and paste it there.',1);return}
  const b=document.getElementById('tqgo');b.disabled=true;say('Opening your details…');location.href='gear.html'}
document.getElementById('tqgo').addEventListener('click',send);
addEventListener('pageshow',e=>{if(e.persisted){const b=document.getElementById('tqgo');b.disabled=false;say('')}});

window.TQL={submit(){clearTimeout(tmr);return run(LV.t.value,true).then(()=>{if(!LV.card.hidden)LV.card.scrollIntoView({block:'nearest',behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'})})},
  input(){clearTimeout(tmr);return run(LV.t.value,false)},
  paste(){clearTimeout(tmr);return run(LV.t.value,true)}};

})();
