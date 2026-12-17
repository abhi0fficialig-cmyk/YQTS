# Content for the 12 service detail pages (service-<slug>.html).
# Edit text here, then run:  python tools/build_service_pages.py

SERVICES = [
    {
        "slug": "electrical-works", "name": "Electrical Works", "icon": "lightning",
        "heading": "Safe, tidy electrical work for Dubai homes and offices",
        "intro": [
            "From a single faulty socket to full rewiring of a villa, our electricians handle every kind of electrical job in Dubai. We work to local safety standards, use quality cables and fittings, and keep the job neat from start to finish.",
            "We start by finding the real cause of the problem, not just the symptom. Every circuit we touch is tested before we leave, and we explain clearly what we did and what to watch for, so you are never left guessing.",
        ],
        "points": [
            "Fault finding for power trips, burning smells and dead sockets",
            "New wiring, rewiring and DB board upgrades",
            "Indoor, outdoor, cove and decorative lighting",
            "Sockets, switches, isolators and dedicated circuits",
            "Every circuit tested and labelled before handover",
        ],
        "deliver": [
            ("magnifying-glass", "Site inspection and fault diagnosis"),
            ("plug", "Socket, switch and light installation"),
            ("circuitry", "DB board, breaker and wiring upgrades"),
            ("check-circle", "Testing, labelling and safety check"),
        ],
    },
    {
        "slug": "plumbing-works", "name": "Plumbing Works", "icon": "drop",
        "heading": "Leaks fixed fast, pipes fitted right the first time",
        "intro": [
            "Leaking taps, blocked drains, low water pressure or a full bathroom refit: our plumbers handle it all for villas, apartments and commercial spaces across Dubai. We carry the common parts with us, so most jobs are finished in one visit.",
            "We trace leaks to the source instead of just patching the damage. New pipework is pressure-tested, joints are sealed properly, and the area is cleaned up before we leave.",
        ],
        "points": [
            "Leak detection and repair in walls, floors and ceilings",
            "Tap, mixer, shower and sanitary ware installation",
            "Water heater installation and repair",
            "Drain cleaning and blockage removal",
            "Pressure-tested pipework before handover",
        ],
        "deliver": [
            ("magnifying-glass", "Leak tracing and diagnosis"),
            ("pipe", "Pipe fitting, rerouting and replacement"),
            ("shower", "Bathroom and kitchen fixtures installed"),
            ("thermometer-hot", "Water heaters fitted and serviced"),
        ],
    },
    {
        "slug": "painting-works", "name": "Painting Works", "icon": "paint-roller",
        "heading": "Clean lines and a smooth finish that lasts",
        "intro": [
            "A fresh coat of paint changes how a room feels. Our painters handle interior and exterior painting for villas, apartments, offices and shops, using quality paints that suit the Dubai heat and humidity.",
            "Good painting is mostly preparation. We fill cracks, sand rough patches and prime the surface before the first coat, and we cover your furniture and floors so the only thing that changes is the walls.",
        ],
        "points": [
            "Interior walls, ceilings, doors and trims",
            "Exterior walls and villa facades",
            "Crack filling, sanding and priming included",
            "Furniture and floors covered and protected",
            "Help choosing colours and finishes",
        ],
        "deliver": [
            ("ruler", "Surface check and colour consultation"),
            ("wrench", "Crack repair, sanding and priming"),
            ("paint-roller", "Two coats with clean, sharp edges"),
            ("broom", "Full clean-up after the job"),
        ],
    },
    {
        "slug": "gypsum-works", "name": "Gypsum Works", "icon": "stack",
        "heading": "Modern ceilings and partitions in gypsum board",
        "intro": [
            "Gypsum board gives you clean, modern ceilings and walls quickly and without heavy construction. We build false ceilings, partitions, TV walls and cove lighting details for homes, offices and shops across Dubai.",
            "Our team sets out the frame level and square, fixes the boards firmly and finishes the joints smooth, so the result is ready for paint with sharp edges and no visible lines.",
        ],
        "points": [
            "False ceilings with cove and recessed lighting",
            "Partitions to divide rooms and offices",
            "Feature walls, TV units and bulkheads",
            "Moisture-resistant board for wet areas",
            "Joints taped and finished ready for paint",
        ],
        "deliver": [
            ("ruler", "Measuring, layout and design advice"),
            ("frame-corners", "Level metal framing"),
            ("stack", "Board fixing and joint finishing"),
            ("lightbulb", "Openings for lights, AC and access panels"),
        ],
    },
    {
        "slug": "demolition", "name": "Demolition", "icon": "hammer",
        "heading": "Safe strip-outs that leave the site ready for work",
        "intro": [
            "Before a renovation can start, the old work has to come out. We remove walls, ceilings, tiles, kitchens, bathrooms and old fit-outs in villas, apartments and commercial units across Dubai.",
            "We protect the parts you are keeping, control dust and noise as much as possible, and take all the debris away. You get a clean, safe site that is ready for the next stage.",
        ],
        "points": [
            "Interior wall and partition removal",
            "Ceiling, tile and flooring strip-out",
            "Kitchen and bathroom removal",
            "Protection for the areas you keep",
            "Debris loaded and cleared from site",
        ],
        "deliver": [
            ("clipboard-text", "Site survey and demolition plan"),
            ("shield-check", "Protection of floors, doors and fixtures"),
            ("hammer", "Careful, controlled removal"),
            ("truck", "Debris removal and site clean-up"),
        ],
    },
    {
        "slug": "fit-out-works", "name": "Fit-Out Works", "icon": "buildings",
        "heading": "Complete fit-outs from empty shell to handover",
        "intro": [
            "We turn empty or tired spaces into finished offices, shops, restaurants and homes. One team handles everything: partitions, ceilings, flooring, electrical, plumbing, painting and final finishes.",
            "Because every trade works under one roof, there is one person to talk to, one schedule to follow and no finger-pointing between contractors. We keep you updated at each stage until the keys are handed back.",
        ],
        "points": [
            "Office, retail, restaurant and residential fit-outs",
            "Partitions, ceilings, flooring and joinery",
            "Electrical, plumbing and AC coordinated in-house",
            "One project lead and a clear schedule",
            "Snag check and clean handover",
        ],
        "deliver": [
            ("clipboard-text", "Planning, layout and costing"),
            ("users-three", "All trades managed by one team"),
            ("calendar-check", "Work tracked against a clear schedule"),
            ("key", "Snag list, clean-up and handover"),
        ],
    },
    {
        "slug": "tile-works", "name": "Tile Works", "icon": "squares-four",
        "heading": "Straight lines and tidy joints in every room",
        "intro": [
            "We lay floor and wall tiles in marble, porcelain and ceramic for kitchens, bathrooms, living areas, balconies and outdoor spaces. Large-format tiles, patterns and feature walls are all part of the job.",
            "A good tiled floor starts with a level base. We prepare the surface, use levelling systems for large tiles and keep grout lines even, so the finish looks sharp and stays solid for years.",
        ],
        "points": [
            "Floor and wall tiling in any material",
            "Large-format porcelain and marble",
            "Waterproofing for bathrooms and wet areas",
            "Neat cuts around fixtures and corners",
            "Grouting, sealing and final clean",
        ],
        "deliver": [
            ("ruler", "Surface check, levelling and layout"),
            ("drop", "Waterproofing where it is needed"),
            ("squares-four", "Tile laying with even joints"),
            ("sparkle", "Grouting, sealing and polishing"),
        ],
    },
    {
        "slug": "plaster-works", "name": "Plaster Works", "icon": "wall",
        "heading": "Straight, smooth walls ready for any finish",
        "intro": [
            "Plastering is the base for everything that comes after it. We apply internal and external cement plaster for new builds, extensions, renovations and repairs across Dubai.",
            "Our plasterers work with straight edges and level guides, so walls come out flat and true. The finish is smooth and crack-free, ready for paint, tiles or decorative coatings.",
        ],
        "points": [
            "Internal and external cement plastering",
            "Repairs to cracked or damaged plaster",
            "Corner beads for sharp, straight edges",
            "Curing done properly to prevent cracks",
            "Surface ready for paint or tiles",
        ],
        "deliver": [
            ("clipboard-text", "Wall inspection and preparation"),
            ("ruler", "Level guides and corner beads"),
            ("wall", "Plaster applied and smoothed"),
            ("check-circle", "Curing and final surface check"),
        ],
    },
    {
        "slug": "block-works", "name": "Block Works", "icon": "cube",
        "heading": "Strong, level block walls built on schedule",
        "intro": [
            "We build block walls for new rooms, extensions, boundary walls and internal partitions. Our masons use quality concrete blocks and the right mortar mix for each job.",
            "Every course is checked for level and alignment as the wall goes up. Openings for doors, windows and services are planned in advance, so the wall is strong, straight and ready for plaster.",
        ],
        "points": [
            "Boundary and compound walls",
            "Room extensions and new partitions",
            "Openings for doors, windows and services",
            "Lintels and reinforcement where needed",
            "Level, plumb and ready for plaster",
        ],
        "deliver": [
            ("ruler", "Setting out and measuring"),
            ("cube", "Block laying with level checks"),
            ("door", "Door, window and service openings"),
            ("broom", "Clean site at the end of each day"),
        ],
    },
    {
        "slug": "aluminium-works", "name": "Aluminium Works", "icon": "frame-corners",
        "heading": "Windows, doors and glass made to fit",
        "intro": [
            "We supply and install aluminium windows, sliding doors, shopfronts, partitions and glass fittings for villas, apartments, offices and shops in Dubai.",
            "Every opening is measured on site, so frames are made to fit properly. We seal them well to keep out dust, heat and noise, and check that every door and window opens, closes and locks smoothly.",
        ],
        "points": [
            "Aluminium windows and sliding doors",
            "Shopfronts and office glass partitions",
            "Shower screens and glass fittings",
            "Repairs to rollers, locks and seals",
            "Frames sealed against dust and heat",
        ],
        "deliver": [
            ("ruler", "Site measuring for an exact fit"),
            ("frame-corners", "Frames made to your sizes and colour"),
            ("wrench", "Installation and sealing"),
            ("lock", "Locks, handles and smooth operation checked"),
        ],
    },
    {
        "slug": "interior-design", "name": "Interior Design", "icon": "armchair",
        "heading": "Spaces that look good and work for you",
        "intro": [
            "We help you plan rooms that look good and work well every day. Layouts, colours, materials, lighting and furniture are all chosen around how you live or work, and around your budget.",
            "Because our own team builds what we design, the plan does not get lost between a designer and a contractor. What you approve on paper is what gets built on site.",
        ],
        "points": [
            "Space planning and room layouts",
            "Colour, material and finish selection",
            "Lighting design for comfort and mood",
            "Furniture and decor suggestions",
            "Design and build by one team",
        ],
        "deliver": [
            ("chats-circle", "Brief, site visit and budget talk"),
            ("pencil-ruler", "Layout and design concept"),
            ("palette", "Materials, colours and lighting plan"),
            ("hammer", "Build and finish by our own team"),
        ],
    },
    {
        "slug": "ac-cleaning-maintenance", "name": "AC Cleaning & Maintenance", "icon": "snowflake",
        "heading": "Cooler air, lower bills and fewer breakdowns",
        "intro": [
            "In Dubai the AC runs almost all year, so it needs regular care. We clean, service and repair split, ducted, window and cassette AC units in homes, offices and shops.",
            "A deep clean removes the dust and mould that block airflow and affect the air you breathe. Your AC cools faster, runs quieter and uses less power, and small problems are caught before they become breakdowns.",
        ],
        "points": [
            "Filter, coil and drain line cleaning",
            "Duct cleaning for central AC systems",
            "Gas top-up and leak checks",
            "Repairs for noise, leaks and poor cooling",
            "Regular maintenance plans available",
        ],
        "deliver": [
            ("magnifying-glass", "Inspection and performance check"),
            ("drop", "Deep cleaning of filters and coils"),
            ("thermometer-cold", "Gas level and cooling test"),
            ("wrench", "Repairs and part replacement"),
        ],
    },
]
