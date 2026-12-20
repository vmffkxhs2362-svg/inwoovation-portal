#!/usr/bin/env python3
"""
Deterministic Trilingual Monograph Publisher — Vol. 99 (EN / DE / JA)
---------------------------------------------------------------------
Commercial Venlo LED Assimilation Light Abatement, Blackout Screen
Thermodynamics, BImSchG / LAI Skyglow Compliance, and Fail-Safe
Moisture Gapping Control.
"""
from __future__ import annotations

import sys
from pathlib import Path

HQ_DIR = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(HQ_DIR / "Engine" / "Scripts"))

from portal_page_factory import (
    create_and_verify_monograph,
    sync_all_article_hreflangs,
)

SPECS = [
    {
        "lang": "en",
        "rel_path": "articles/article-99-venlo-led-assimilation-light-abatement-blackout-screen-bimschg-moisture-gapping.html",
        "domain_hint": "lighting led blackout screen bimschg thermodynamics dehumidification venlo",
        "title": "Venlo LED Light Abatement, Blackout Screens & BImSchG | Inwoovation",
        "meta_desc": "Engineering guide to commercial Venlo LED light-emission abatement, 99.5% blackout screen thermodynamics, BImSchG/LAI skyglow compliance, moisture gapping, and PLC fail-safe interlocks.",
        "short_breadcrumb": "Vol. 99: LED Light Abatement & Blackout Screens",
        "badge": "📚 CEA Photobiology & Environmental Compliance · Vol. 99",
        "h1": "Venlo Greenhouse LED Assimilation Light Abatement, Blackout Screen Thermodynamics & BImSchG Skyglow Compliance",
        "reading_time": "16 min read",
        "sections": [
            (
                "1. Optical Physics of Upward Skyglow from High-Intensity Red-Blue LED Arrays",
                """<p>Modern high-wire cucumber and tomato Venlo glasshouses across Northern and Central Europe—including dense peri-urban clusters such as the Franconian <em>Knoblauchsland</em> (Nürnberg–Fürth) and Dutch Westland—deploy 220 to 340 &mu;mol&middot;m<sup>&minus;2</sup>&middot;s<sup>&minus;1</sup> of high-efficacy (3.4–3.8 &mu;mol&middot;J<sup>&minus;1</sup>) red-blue LED toplighting coupled with intra-canopy interlighting. When winter photoperiods extend past astronomical dusk (16:30–23:00 CET) or begin before civil dawn (02:00–07:00 CET), any temporary mechanical or electrical fault in the horizontal roof and vertical gable blackout screens releases an intense magenta-violet upward radiance plume visible for 10 to 25 km under low stratiform cloud decks.</p>
<p>As demonstrated during a December 2026 winter cucumber commissioning run in Fürth's Knoblauchsland—where a 15-minute automatic blackout-screen fault triggered municipal police inspection and forced an immediate lighting shutdown—light-emission engineering is no longer an optional civic courtesy. It is a hard operational availability gate governed by the German Federal Immission Control Act (<em>Bundes-Immissionsschutzgesetz</em>, BImSchG &sect;&sect; 3, 22) and Dutch <em>Activiteitenbesluit</em> / <em>Besluit activiteiten leefomgeving</em> (Bal) strict roof-and-facade screening mandates.</p>
<div class="formula-box">
  &Phi;<sub>up,emit</sub> = &Phi;<sub>LED</sub> &middot; [ &rho;<sub>canopy</sub> &middot; (1 &minus; &tau;<sub>can</sub>) + &rho;<sub>floor</sub> &middot; &tau;<sub>can</sub> + f<sub>up,direct</sub> ] &middot; (1 &minus; &eta;<sub>screen</sub>) &middot; &tau;<sub>glass</sub>(&theta;)
</div>
<p>Even with purely downward-aimed top-light optics (<em>f</em><sub>up,direct</sub> &lt; 0.02), commercial Venlo houses exhibit a substantial upward hemispherical photon return. White high-reflectance ground cover foil exhibits diffuse reflectance &rho;<sub>floor</sub> = 0.78–0.86, while young winter cucumber or tomato canopies reflect &rho;<sub>canopy</sub> = 0.06–0.09 in 450 nm blue and 660 nm red bands and up to 0.42–0.50 in 730 nm far-red. With an open screen (&eta;<sub>screen</sub> = 0) and standard low-iron horticultural glass (&tau;<sub>glass</sub> = 0.89–0.91), a 1.0-hectare house running 280 &mu;mol&middot;m<sup>&minus;2</sup>&middot;s<sup>&minus;1</sup> (~60 W<sub>PAR</sub>&middot;m<sup>&minus;2</sup>) radiates roughly 50 to 95 kW of optical flux upward into the atmosphere, creating an intense narrow-band magenta luminance signature because the human photopic and scotopic eye contrasts saturated 450 nm + 660 nm emissions starkly against sodium-free rural night skies.</p>
<p>Cloud base altitude dramatically multiplies the visual footprint. Under clear winter skies, Rayleigh scattering scales as &lambda;<sup>&minus;4</sup>, making the 450 nm blue peak scatter 4.6 times more strongly per photon than 660 nm red light. Under low winter stratus clouds (ceiling height 300–600 m, effective cloud albedo 0.65–0.80), diffuse back-reflection illuminates residential neighborhoods several kilometers away, raising vertical illuminance <em>E</em><sub>v</sub> on bedroom windows well above regulatory thresholds even when direct line-of-sight to the greenhouse fixtures is blocked by buildings or noise berms.</p>""",
            ),
            (
                "2. Regulatory Engineering Thresholds: German BImSchG / LAI vs. Dutch Bal Light-Screening Mandates",
                """<p>Engineers designing Venlo installations in Bavaria, North Rhine-Westphalia, or across the Dutch border must reconcile two distinct regulatory paradigms: immission-point illuminance limits at neighboring facades (Germany's LAI <em>Licht-Leitlinie</em> under BImSchG) versus source-side percentage screening mandates (Netherlands). Both frameworks demand sub-1% optical leakage across roof ridges, truss-post junctions, gutter seals, and gable walls whenever assimilation lamps operate during nocturnal windows.</p>
<table class="eng-table">
  <thead>
    <tr>
      <th>Regulatory Parameter</th>
      <th>Germany (BImSchG / LAI Licht-Leitlinie)</th>
      <th>Netherlands (Bal / Glastuinbouw)</th>
      <th>Engineering Design Target</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Residential Nocturnal Limit (22:00–06:00)</td>
      <td><em>E</em><sub>v</sub> &le; 1.0 lx (WA/WR pure residential); <em>k</em>-glare factor &le; 32</td>
      <td>98% top blackout from dusk to dawn (0.5 h post-sunset to sunrise)</td>
      <td>&ge; 99.0% integrated roof + &ge; 98.5% facade optical attenuation</td>
    </tr>
    <tr>
      <td>Mixed / Village Zone (MI / MD / Knoblauchsland)</td>
      <td><em>E</em><sub>v</sub> &le; 1.0 lx (22:00–06:00) / &le; 3.0 lx (06:00–22:00)</td>
      <td>98% side-wall blackout whenever installed capacity &gt; 15,000 lx</td>
      <td>Zero direct fixture visibility + continuous EPDM/brush edge seals</td>
    </tr>
    <tr>
      <td>Spectral Blue-Hazard Sensitivity</td>
      <td>High glare weight for 440–480 nm narrowband LED peaks</td>
      <td>Applies identically to HPS and full-LED narrowband spectra</td>
      <td>Enforce blackout closure before firing &gt; 5% blue LED channels</td>
    </tr>
    <tr>
      <td>Permitted Humidity Gapping Window</td>
      <td>Subject to zero visible skyglow breach at immission boundary</td>
      <td>Conditional small gaps only under strict outdoor lux / timing windows</td>
      <td>Use double-baffle labyrinth screen or active latent dehumidification</td>
    </tr>
  </tbody>
</table>
<p>In Germany, the LAI guideline evaluates both room brightening (<em>Raumaufhellung</em>, measured as vertical illuminance <em>E</em><sub>v</sub> in lux on the nearest residential window plane) and psychological glare (<em>Blendung</em>, evaluated via proportional constant <em>k</em> = <em>I</em><sub>max</sub> / (<em>d</em><sup>2</sup> &middot; &radic;&Omega;<sub>s</sub>)). Crucially, narrowband red-blue LED spectra contain strong 660 nm energy where the CIE photopic luminous efficiency function <em>V</em>(&lambda;) drops to 0.061, yet residential complaints are frequently triggered by chromatic contrast and 450 nm twilight scatter long before a standard lux meter crosses 1.0 lx. Consequently, Bavarian municipal building permits (<em>Baugenehmigungen</em>) for modern peri-urban greenhouses routinely embed explicit source-side operational conditions: 99% horizontal roof blackout plus 99% vertical side-wall blackout whenever LEDs operate outside daylight hours, backed by automated hardware interlocks.</p>""",
            ),
            (
                "3. Blackout Screen Thermodynamics: Radiative Trapping, Sensible Heat Gain & Humidity Accumulation",
                """<p>Closing a 99.5% to 99.9% opaque blackout screen—typically woven from multi-layer aluminized polyester strips bonded to black polyethylene backing (mass 180–240 g&middot;m<sup>&minus;2</sup>, emissivity &epsilon;<sub>top</sub> &approx; 0.18–0.25, &epsilon;<sub>bot</sub> &approx; 0.85–0.90)—transforms the greenhouse microclimate into a tightly coupled thermodynamic chamber. Unlike porous energy-saving screens designed for high vapor permeability (120–180 g&middot;m<sup>&minus;2</sup>&middot;h<sup>&minus;1</sup>), high-attenuation blackout textiles exhibit extremely low air and moisture diffusivity (typically &lt; 20–35 g&middot;m<sup>&minus;2</sup>&middot;h<sup>&minus;1</sup> across a 1.0 kPa vapor pressure gradient).</p>
<div class="formula-box">
  q<sub>sens,net</sub> = P<sub>LED,elec</sub> &middot; (1 &minus; &eta;<sub>chem</sub>) &minus; &lambda;<sub>v</sub> &middot; E<sub>transp</sub> &minus; U<sub>roof+screen</sub> &middot; (T<sub>in</sub> &minus; T<sub>out</sub>)
</div>
<p>Consider a commercial high-wire cucumber crop under 280 &mu;mol&middot;m<sup>&minus;2</sup>&middot;s<sup>&minus;1</sup> of 3.6 &mu;mol&middot;J<sup>&minus;1</sup> LED lighting. Electrical power input is <em>P</em><sub>LED,elec</sub> = 77.8 W&middot;m<sup>&minus;2</sup>. Roughly 5–7% converts to chemical biomass, leaving ~73 W&middot;m<sup>&minus;2</sup> of combined sensible and latent heat load inside the compartment. Under a closed 99.5% aluminized blackout screen, the overall roof heat-transfer coefficient drops from <em>U</em><sub>glass</sub> &approx; 6.2 W&middot;m<sup>&minus;2</sup>&middot;K<sup>&minus;1</sup> down to <em>U</em><sub>eff</sub> &approx; 2.1–2.4 W&middot;m<sup>&minus;2</sup>&middot;K<sup>&minus;1</sup>. When winter outdoor temperatures sit between &minus;2 &deg;C and +6 &deg;C, passive conductive heat loss through the closed roof is only 38 to 55 W&middot;m<sup>&minus;2</sup>—leaving a net thermal surplus of +18 to +35 W&middot;m<sup>&minus;2</sup> that rapidly pushes air temperature above the 21–22 &deg;C cucumber target if cooling is absent.</p>
<p>Simultaneously, illuminated stomata open vigorously. A mature cucumber canopy (LAI = 3.2–3.8) transpiring under 280 &mu;mol&middot;m<sup>&minus;2</sup>&middot;s<sup>&minus;1</sup> releases <em>E</em><sub>transp</sub> = 95 to 140 g<sub>H2O</sub>&middot;m<sup>&minus;2</sup>&middot;h<sup>&minus;1</sup> (equivalent to 65–95 W&middot;m<sup>&minus;2</sup> of latent energy). Because the blackout cloth blocks buoyancy-driven vapor transport into the cold roof attic where condensation on the glass normally removes moisture, compartment relative humidity (RH) surges from 76% toward 92–96% within 25 to 40 minutes. Vapor Pressure Deficit (VPD) collapses below 0.25 kPa, halting calcium transport to expanding fruit tips and opening an immediate infection window for <em>Botrytis cinerea</em> and downy mildew (<em>Pseudoperonospora cubensis</em>).</p>""",
            ),
            (
                "4. Moisture Gapping Physics vs. Zero-Leakage Double-Baffle & Active Latent Dehumidification",
                """<p>Historically, growers relieved humidity buildup under blackout screens by introducing a small screen gap (&Delta;<em>A</em><sub>gap</sub> = 1.5% to 5.0% of floor area) combined with cracked ridge vents. However, optical ray-tracing proves that even a 3% linear gap beneath active red-blue LEDs increases upward skyglow leakage from 0.4% to 6.5–9.2% because the aluminum edge strips and white truss chords act as high-angle specular reflectors channeling light directly through the open slit.</p>
<div class="formula-box">
  m&#775;<sub>H2O,gap</sub> = C<sub>d</sub> &middot; A<sub>gap</sub> &middot; &radic;( 2 &middot; &Delta;P<sub>stack</sub> / &rho;<sub>air</sub> ) &middot; (x<sub>in</sub> &minus; x<sub>attic</sub>) &nbsp;|&nbsp; &Delta;P<sub>stack</sub> = &rho;<sub>air</sub> &middot; g &middot; H<sub>eff</sub> &middot; (T<sub>in</sub> &minus; T<sub>attic</sub>) / T<sub>in</sub>
</div>
<p>Three engineered architectures eliminate the fatal trade-off between BImSchG skyglow compliance and greenhouse humidity control:</p>
<table class="eng-table">
  <thead>
    <tr>
      <th>Dehumidification Architecture</th>
      <th>Optical Leakage (%)</th>
      <th>Latent Removal Capacity (g&middot;m<sup>&minus;2</sup>&middot;h<sup>&minus;1</sup>)</th>
      <th>Thermal Recovery / COP</th>
      <th>Ideal Deployment Context</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Single Blackout Screen + 3% Moisture Gap</td>
      <td>6.5 – 9.2% (Non-Compliant)</td>
      <td>60 – 95</td>
      <td>Net Heat Loss (&minus;18 to &minus;30 W&middot;m<sup>&minus;2</sup>)</td>
      <td>Rural zones without nocturnal blackout mandate only</td>
    </tr>
    <tr>
      <td>Double-Layer Staggered Labyrinth Screen</td>
      <td>0.15 – 0.45% (Compliant)</td>
      <td>55 – 85</td>
      <td>Partial retention (attic condensation)</td>
      <td>Retrofit Venlo houses with dual truss-wire beds</td>
    </tr>
    <tr>
      <td>Vertical Air-Mixing Fans + Perforated Ducts (AVS)</td>
      <td>&lt; 0.30% (Zero Gap)</td>
      <td>70 – 110</td>
      <td>Sensible mixing from dry outdoor intake</td>
      <td>Standard winter LED houses (15–25 m<sup>3</sup>&middot;m<sup>&minus;2</sup>&middot;h<sup>&minus;1</sup>)</td>
    </tr>
    <tr>
      <td>Closed-Loop Heat-Pump Dehumidifier (LHR)</td>
      <td>&lt; 0.20% (100% Sealed)</td>
      <td>110 – 160</td>
      <td>COP<sub>th</sub> 4.2 – 5.4 (Recovers 0.68 kWh/kg H<sub>2</sub>O)</td>
      <td>New semi-closed Venlo &amp; BMLEH grant-funded projects</td>
    </tr>
  </tbody>
</table>
<p>In a double-layer staggered labyrinth (two separate blackout or blackout + high-emissivity aluminized energy screens mounted 25–35 cm apart vertically), the lower screen opens 3–4% at the south truss while the upper screen opens 3–4% at the opposite north truss. Moist air traverses the horizontal plenum laterally between the two sheets before escaping to the cold roof glass, while any upward-traveling photon must undergo at least three diffuse reflections against matte-black inner surfaces (reflectance &lt; 0.05), yielding net optical attenuation &gt; 99.6% with zero direct ray escape.</p>
<p>For high-density peri-urban glasshouses where both energy efficiency and absolute light containment are prioritized, pairing a 100% sealed single blackout cloth with under-gutter perforated air-distribution ducts (mixing cold, low-absolute-humidity outdoor air at 5–12 m<sup>3</sup>&middot;m<sup>&minus;2</sup>&middot;h<sup>&minus;1</sup>) or refrigerant latent heat-recovery dehumidifiers maintains 0.55–0.80 kPa VPD continuously while reclaiming 65–85 W&middot;m<sup>&minus;2</sup> of condensation enthalpy back into the low-temperature pipe rail loop.</p>""",
            ),
            (
                "5. Fail-Safe PLC Screen-Interlock State Machine & Commissioning Protocol",
                """<p>The Knoblauchsland December 2026 blackout-screen incident underscores a critical software and electrical vulnerability: standard climate computers often command screen closure and LED ignition on independent time schedules. If a slip clutch wears, a push-pull rack pin shears, a motor thermal overload trips, or a commissioning technician manually overrides the screen drive to inspect a limit switch while LEDs are energized, the lighting contactors remain latched and broadcast visible skyglow across the entire district within seconds.</p>
<p>To guarantee zero-incident compliance under BImSchG, modern Venlo installations must enforce a hardware-and-PLC <strong>Screen-Interlock State Machine</strong> across every lighting compartment:</p>
<div class="formula-box">
  LED_ENABLE = (SOLAR_ELEV &gt; &minus;2.0&deg;) OR [ LIMIT_ROOF_CLOSED AND LIMIT_GABLE_CLOSED AND (SCREEN_POS &ge; 99.5%) AND (TORQUE_FAULT == 0) ]
</div>
<p>Key engineering safeguards required during both initial commissioning and seasonal winter restart include:</p>
<ul>
  <li><strong>Dual Redundant End-Stop Verification:</strong> Never rely solely on motor runtime estimation (dead-reckoning seconds). Wire physical inductive proximity switches or Hall-effect closed-position contacts on every independently driven roof and gable screen bay into a series safety-relay string that cuts the 0–10 V / DALI dimming enable signal if any bay drifts below 99.5% closed during nocturnal hours.</li>
  <li><strong>5-Minute Staggered Ignition Ramp with Pre-Check:</strong> Before dusk-to-dawn commissioning runs, execute a dry blackout-closure test 30 minutes prior to sunset while ambient daylight masks minor seam gaps, inspect all truss-post seals and gutter brushes from the interior with house lights off, and enable a 0–100% soft-start dimmer ramp only after all inductive limit switches register closed for 120 consecutive seconds.</li>
  <li><strong>Exterior Skyglow Photodiode Sentinel:</strong> Mount a weatherproof upward-facing silicon photodiode or small lux sensor above the closed screen inside the roof attic (between the blackout cloth and the glass roof). A sudden jump above 15 lx in the dark attic triggers an automatic soft-dim to 5% standby within 10 seconds and pushes an immediate SMS/SCADA alarm to the duty grower—preventing a 15-minute unmonitored light-leakage event.</li>
  <li><strong>Cold-Shock &amp; Rain-Freeze Torque Protection:</strong> In sub-zero winter nights (&minus;5 to &minus;10 &deg;C), roof-glass condensation can freeze along screen wire profiles. Pre-heat the upper crop heating rail by +4 &deg;C for 20 minutes prior to screen movement and monitor VFD motor current draw (&Delta;<em>I</em> &gt; 120% nominal) to detect binding before a gearbox shear pin snaps.</li>
</ul>""",
            ),
            (
                "6. Economic CAPEX/OPEX Analysis & German BMLEH / BLE Energy-Efficiency Co-Funding",
                """<p>Upgrading a 2.0-hectare Venlo glasshouse from legacy porous thermal curtains to a BImSchG-compliant 99.5% blackout plus latent dehumidification architecture represents a capital expenditure of &euro;32 to &euro;54 per m<sup>2</sup> (&euro;640,000–&euro;1,080,000 total) depending on whether double-screen wire beds and heat-pump dehumidifiers are installed concurrently. However, when evaluated jointly across energy savings and regulatory risk avoidance, payback periods compress sharply.</p>
<p>First, replacing a single porous curtain with an aluminized blackout + energy screen cuts winter nocturnal heating demand by 38% to 52% (saving 9 to 14 m<sup>3</sup> natural-gas-equivalent per m<sup>2</sup> annually). At late-2026 European energy tariffs (Dutch TTF ~78–80 EUR&middot;MWh<sup>&minus;1</sup> plus German CO<sub>2</sub> pricing under BEHG/ETS2), thermal savings alone generate &euro;7.80 to &euro;11.50&middot;m<sup>&minus;2</sup>&middot;yr<sup>&minus;1</sup>. Second, qualifying high-efficiency multi-layer screen installations and heat-recovery dehumidifiers are eligible under Germany's <strong>BMLEH / BLE Bundesprogramm Energieeffizienz</strong> (up to 30–40% direct investment grant for proven CO<sub>2</sub> abatement measures, alongside regional Bavarian <strong>BaySL / BayAFP</strong> support programs). Finally, avoiding even a single 10-day municipal LED prohibition order during peak winter cucumber or tomato pricing (€2.60–€3.40/kg) preserves &euro;12 to &euro;19&middot;m<sup>&minus;2</sup> in winter gross margin—making fail-safe light-abatement hardware one of the highest-ROI risk shields in modern commercial CEA.</p>""",
            ),
        ],
        "faqs": [
            (
                "Why did a 15-minute winter blackout-screen fault create a pink-violet glow visible across an entire city?",
                "High-wire LED arrays deliver 220–340 &mu;mol&middot;m&minus;2&middot;s&minus;1 concentrated in narrow 450 nm blue and 660 nm red peaks. Reflected light from white ground foil (&rho; &approx; 0.82) and canopy leaves escapes at 50–95 kW per hectare through an unscreened Venlo roof. Under low winter stratus clouds (300–600 m ceiling), diffuse cloud reflection and strong &lambda;&minus;4 blue scattering broadcast a high-contrast magenta skyglow across 10–25 km.",
            ),
            (
                "How can growers control humidity under a 99.5% closed blackout screen without violating BImSchG light limits?",
                "Instead of opening a single-layer moisture gap (which raises light leakage from 0.4% to 6–9%), growers should deploy either a double-layer staggered labyrinth screen (offset 3% gaps separated by matte-black surfaces maintaining &gt;99.6% attenuation), under-gutter dry-air mixing ducts (AVS), or closed-loop heat-pump dehumidifiers recovering 0.68 kWh of latent enthalpy per kg of condensed water.",
            ),
            (
                "What hardware interlock prevents accidental LED skyglow during winter commissioning?",
                "Wire physical inductive limit switches on every roof and gable blackout bay in series with the LED 0–10 V / DALI enable relay so nocturnal lighting cannot energize unless all bays confirm &ge;99.5% closure, backed by an attic photodiode sentinel that auto-dims fixtures to 5% within 10 seconds if attic illuminance exceeds 15 lx.",
            ),
        ],
        "references": [
            "Bund/Länder-Arbeitsgemeinschaft für Immissionsschutz (LAI): Hinweise zur Messung, Beurteilung und Minderung von Lichtimmissionen (BImSchG &sect;&sect; 3, 22).",
            "Wageningen University & Research (WUR) Greenhouse Horticulture: Energy-Saving & Blackout Screen Thermodynamics, Moisture Transport, and Light-Abatement Audits (2023–2026).",
            "BMLEH / BLE / FNR: Bundesprogramm zur Steigerung der Energieeffizienz und CO2-Einsparung in Landwirtschaft und Gartenbau (Förderrichtlinie 2026).",
            "DIN V 18599 / CIE 150:2017: Guide on the Limitation of the Effects of Obtrusive Light from Outdoor Lighting Installations.",
        ],
    },
    {
        "lang": "de",
        "rel_path": "articles/de/article-99-led-assimilationslicht-lichtemission-verdunkelungsschirm-bimschg-entfeuchtung-venlo.html",
        "domain_hint": "lighting led blackout screen bimschg thermodynamics dehumidification venlo",
        "title": "Venlo LED-Lichtemission, Verdunkelungsschirm & BImSchG | Inwoovation",
        "meta_desc": "Ingenieur-Leitfaden zu LED-Assimilationslicht, Lichtimmissionen nach BImSchG/LAI, 99,5%-Verdunkelungsschirm-Thermodynamik, Entfeuchtung ohne Lichtaustritt und SPS-Verriegelung im Venlo-Gewächshaus.",
        "short_breadcrumb": "Band 99: LED-Lichtemission & Verdunkelungsschirme",
        "badge": "🇩🇪 Fachmonographie Gewächshaustechnik & BImSchG · Band 99",
        "h1": "LED-Assimilationslicht im Venlo-Gewächshaus: Lichtemissionsschutz nach BImSchG, Verdunkelungsschirm-Thermodynamik und kondensationsfreie Entfeuchtung",
        "reading_time": "16 Min. Lesezeit",
        "sections": [
            (
                "1. Optische Physik des nächtlichen Lichtscheins bei rot-blauen LED-Assimilationsanlagen",
                """<p>Moderne Hochdraht-Gurken- und Tomaten-Venlo-Gewächshäuser in Ballungsräumen wie dem fränkischen Knoblauchsland (Nürnberg/Fürth) oder dem niederländischen Westland setzen im Winterhalbjahr hocheffiziente LED-Toplight- und Interlight-Systeme mit 220 bis 340 &mu;mol&middot;m<sup>&minus;2</sup>&middot;s<sup>&minus;1</sup> (Systemeffizienz 3,4–3,8 &mu;mol&middot;J<sup>&minus;1</sup>) ein. Sobald die Belichtungszeit über die bürgerliche Dämmerung hinaus in die Abend- oder frühen Morgenstunden reicht, führt bereits ein kurzzeitiger mechanischer oder elektronischer Ausfall der automatischen Verdunkelungsschirme zu einem weithin sichtbaren rosa-violetten Lichtschein über dem gesamten Stadtgebiet.</p>
<p>Ein praxisnaher Vorfall im Dezember 2026 im Nürnberger Knoblauchsland (Fürth) während eines Probelaufs rot-blauer Gurken-Belichtungsanlagen zeigte dies exemplarisch: Eine rund fünfzehnminütige Störung der automatischen Verdunkelungsschirme löste eine behördliche Kontrolle durch die Polizeiinspektion und die sofortige Abschaltung der Anlage bis zur Instandsetzung aus. Immissionsschutz nach dem Bundes-Immissionsschutzgesetz (BImSchG &sect;&sect; 3, 22) ist damit eine direkte betriebliche Verfügbarkeitsgrenze für jeden Unterglasbetrieb.</p>
<div class="formula-box">
  &Phi;<sub>auf,emit</sub> = &Phi;<sub>LED</sub> &middot; [ &rho;<sub>Bestand</sub> &middot; (1 &minus; &tau;<sub>Best</sub>) + &rho;<sub>Boden</sub> &middot; &tau;<sub>Best</sub> + f<sub>auf,direkt</sub> ] &middot; (1 &minus; &eta;<sub>Schirm</sub>) &middot; &tau;<sub>Glas</sub>(&theta;)
</div>
<p>Selbst bei präzise nach unten gerichteter LED-Optik (<em>f</em><sub>auf,direkt</sub> &lt; 0,02) entsteht im Gewächshaus ein erheblicher nach oben gerichteter Photonenstrom. Weiße Bodenabdeckfolien weisen einen diffusen Reflexionsgrad von &rho;<sub>Boden</sub> = 0,78–0,86 auf, während junge Winterbestände 6 bis 9 % im 450-nm-Blau- und 660-nm-Rotbereich sowie bis zu 45 % im 730-nm-Fernrot reflektieren. Bei geöffnetem oder gestörtem Schirm (&eta;<sub>Schirm</sub> = 0) und eisenarmem Weißglas (&tau;<sub>Glas</sub> &approx; 0,90) strahlt ein 1,0-Hektar-Gewächshaus bei 280 &mu;mol&middot;m<sup>&minus;2</sup>&middot;s<sup>&minus;1</sup> rund 50 bis 95 kW optische Strahlungsleistung in den Nachthimmel ab.</p>
<p>Eine tiefe winterliche Stratus-Wolkendecke (Wolkenuntergrenze 300–600 m, Reflexionsalbedo 0,65–0,80) verstärkt die Fernwirkung drastisch. Aufgrund der Rayleigh-Streuung (&sim; &lambda;<sup>&minus;4</sup>) wird der 450-nm-Blauanteil pro Photon rund 4,6-mal stärker in der Atmosphäre gestreut als 660-nm-Rotlicht. Die Kombination aus gesättigtem Rot-Blau-Spektrum und diffuser Wolkenrückstreuung erzeugt einen extrem kontrastreichen Magenta-Horizont, der selbst bei moderaten Lux-Werten sofortige Anwohnerbeschwerden auslöst.</p>""",
            ),
            (
                "2. Rechtliche Richtwerte: Deutsche BImSchG / LAI-Licht-Leitlinie im Vergleich zum niederländischen Bal",
                """<p>Für Betriebsleiter, Planer und Gärtnermeister-Kandidaten im geschützten Gemüsebau ist die saubere Trennung zwischen dem deutschen Immissionsort-Ansatz (LAI-Hinweise zur Messung, Beurteilung und Minderung von Lichtimmissionen nach BImSchG) und der niederländischen Quell-Abschirmungspflicht (<em>Besluit activiteiten leefomgeving</em>, Bal) entscheidend. In der Genehmigungspraxis bayerischer und nordrhein-westfälischer Bauämter werden beide Anforderungen heute meist kombiniert als Nebenbestimmung im Genehmigungsbescheid festgeschrieben.</p>
<table class="eng-table">
  <thead>
    <tr>
      <th>Regulatorischer Kennwert</th>
      <th>Deutschland (BImSchG / LAI-Licht-Leitlinie)</th>
      <th>Niederlande (Bal / Gewächshaus-Standard)</th>
      <th>Ingenieur-Auslegungsziel</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Nachtrichtwert Wohngebiet (22:00–06:00 Uhr)</td>
      <td><em>E</em><sub>v</sub> &le; 1,0 lx (WA/WR); Blendungs-Proportionalitätsfaktor <em>k</em> &le; 32</td>
      <td>Mind. 98 % Dachverdunkelung von Sonnenuntergang bis Sonnenaufgang</td>
      <td>&ge; 99,0 % Dach- + &ge; 98,5 % Fassaden-Lichtdämpfung</td>
    </tr>
    <tr>
      <td>Misch- / Dorfgebiet (MI / MD / Knoblauchsland)</td>
      <td><em>E</em><sub>v</sub> &le; 1,0 lx (22:00–06:00) bzw. &le; 3,0 lx (06:00–22:00)</td>
      <td>98 % Seitenwand-Abschirmung ab &gt; 15.000 lx Beleuchtungsstärke</td>
      <td>Keine direkte Leuchtensichtbarkeit + EPDM-/Bürstendichtungen</td>
    </tr>
    <tr>
      <td>Spektrale Empfindlichkeit (450 nm + 660 nm)</td>
      <td>Starke psychologische Auffälligkeit trotz niedrigem <em>V</em>(&lambda;) bei 660 nm</td>
      <td>Gilt gleichermaßen für SON-T (HPS) und schmalbandige LED-Arrays</td>
      <td>Blaukanal (&gt; 5 %) erst nach bestätigtem Schirmschluss freigeben</td>
    </tr>
    <tr>
      <td>Feuchtespalt (Entfeuchtungsspalt)</td>
      <td>Nur zulässig bei vollständiger Einhaltung der Immissionsgrenzen</td>
      <td>Kleine Spalte nur in eng begrenzten Dämmerungs-/Außenlichtfenstern</td>
      <td>Doppel-Labyrinth-Schirm oder aktive latente Entfeuchtung</td>
    </tr>
  </tbody>
</table>
<p>Bei der Beurteilung nach LAI werden sowohl die <strong>Raumaufhellung</strong> (vertikale Beleuchtungsstärke <em>E</em><sub>v</sub> in Lux in der Fensterebene schutzbedürftiger Wohnräume) als auch die <strong>psychologische Blendung</strong> über den Faktor <em>k</em> bewertet. Da das menschliche Auge im schmalbandigen 660-nm-Rot nur etwa 6 % der maximalen Hellempfindlichkeit erreicht, unterschätzen einfache Luxmeter häufig die subjektive Störwirkung von LED-Gewächshäusern. Eine baulich und steuerungstechnisch garantierte Resttransmission unter 0,5 bis 1,0 % über Dachfirst, Giebelwand und Binderanschlüsse ist daher der einzig rechtssichere Auslegungsstandard.</p>""",
            ),
            (
                "3. Thermodynamik geschlossener Verdunkelungsschirme: Wärmestau, Transpiration und Feuchtefalle",
                """<p>Das vollständige Schließen eines &ge; 99,5 % lichtdichten Verdunkelungsschirms (mehrlagiges aluminisiertes Polyestergewebe mit schwarzer PE-Rückschicht, Flächengewicht 180–240 g&middot;m<sup>&minus;2</sup>, Oberseiten-Emissionsgrad &epsilon;<sub>oben</sub> &approx; 0,20) verändert die Energie- und Massenbilanz des Gewächshauses fundamental. Während hochdurchlässige Energieschirme 120 bis 180 g&middot;m<sup>&minus;2</sup>&middot;h<sup>&minus;1</sup> Wasserdampf passieren lassen, sperren Verdunkelungsgewebe den konvektiven Feuchteaustausch zum kalten Glasdach auf unter 20 bis 35 g&middot;m<sup>&minus;2</sup>&middot;h<sup>&minus;1</sup> ab.</p>
<div class="formula-box">
  q<sub>sens,netto</sub> = P<sub>LED,el</sub> &middot; (1 &minus; &eta;<sub>chem</sub>) &minus; &lambda;<sub>v</sub> &middot; E<sub>Transp</sub> &minus; U<sub>Dach+Schirm</sub> &middot; (T<sub>innen</sub> &minus; T<sub>außen</sub>)
</div>
<p>Bei einer typischen Winter-Gurkenkultur unter 280 &mu;mol&middot;m<sup>&minus;2</sup>&middot;s<sup>&minus;1</sup> (3,6 &mu;mol&middot;J<sup>&minus;1</sup>) beträgt die elektrische Anschlussleistung <em>P</em><sub>LED,el</sub> = 77,8 W&middot;m<sup>&minus;2</sup>. Nach Abzug der photosynthetischen Bindung verbleiben rund 73 W&middot;m<sup>&minus;2</sup> als thermische Last im Kulturraum. Gleichzeitig senkt der geschlossene Aluschirm den Wärmedurchgangskoeffizienten des Venlo-Dachs von <em>U</em><sub>Glas</sub> &approx; 6,2 W&middot;m<sup>&minus;2</sup>&middot;K<sup>&minus;1</sup> auf <em>U</em><sub>eff</sub> &approx; 2,1–2,4 W&middot;m<sup>&minus;2</sup>&middot;K<sup>&minus;1</sup>. Bei milden Winterabenden zwischen 0 &deg;C und +6 &deg;C beträgt der reine Transmissionswärmeverlust nur 35 bis 50 W&middot;m<sup>&minus;2</sup>, sodass ein fühlbarer Wärmeüberschuss entsteht.</p>
<p>Noch kritischer wirkt die latente Feuchtelast: Ein voll entwickelter Gurken- oder Tomatenbestand (LAI 3,2–3,8) transpiriert unter Assimilationslicht 95 bis 140 g<sub>H2O</sub>&middot;m<sup>&minus;2</sup>&middot;h<sup>&minus;1</sup> (entsprechend 65–95 W&middot;m<sup>&minus;2</sup> Verdampfungsenthalpie). Da der Feuchteabzug an das kalte Deckglas durch den dichten Schirm unterbrochen ist, steigt die relative Luftfeuchte innerhalb von 25 bis 40 Minuten von 76 % auf über 92–95 % an. Das Sättigungsdefizit (VPD) fällt unter 0,25 kPa, der Kalzium-Massentransport in junge Blätter und Früchte stagniert, und das Risiko für Grauschimmel (<em>Botrytis cinerea</em>) sowie Falschen Mehltau steigt sprunghaft an.</p>""",
            ),
            (
                "4. Entfeuchtungsspalt (Gapping) vs. lichtdichtes Doppel-Labyrinth und aktive latente Wärmerückgewinnung",
                """<p>In älteren Anlagen wird überschüssige Luftfeuchte unter dem Verdunkelungsschirm häufig durch einen sogenannten Entfeuchtungsspalt (&Delta;<em>A</em><sub>Spalt</sub> = 2 bis 5 %) in Verbindung mit minimaler Dachlüftung abgeführt. Optische Messungen belegen jedoch, dass bereits ein 3-%-Spalt unter laufenden LED-Leuchten die nach oben entweichende Lichtmenge von 0,4 % auf 6,5 bis 9,2 % hochschnellen lässt, da Aluminiumprofile und weiße Binder als Spiegel wirken.</p>
<div class="formula-box">
  m&#775;<sub>H2O,Spalt</sub> = C<sub>d</sub> &middot; A<sub>Spalt</sub> &middot; &radic;( 2 &middot; &Delta;P<sub>Auftrieb</sub> / &rho;<sub>Luft</sub> ) &middot; (x<sub>innen</sub> &minus; x<sub>Dachraum</sub>) &nbsp;|&nbsp; &Delta;P<sub>Auftrieb</sub> = &rho;<sub>Luft</sub> &middot; g &middot; H<sub>eff</sub> &middot; (T<sub>innen</sub> &minus; T<sub>Dachraum</sub>) / T<sub>innen</sub>
</div>
<table class="eng-table">
  <thead>
    <tr>
      <th>Entfeuchtungskonzept</th>
      <th>Rest-Lichtaustritt (%)</th>
      <th>Entfeuchtungsleistung (g&middot;m<sup>&minus;2</sup>&middot;h<sup>&minus;1</sup>)</th>
      <th>Energetische Bilanz / COP</th>
      <th>Empfohlener Einsatzbereich</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Einzel-Verdunkelungsschirm + 3-%-Spalt</td>
      <td>6,5 – 9,2 % (Nicht BImSchG-konform)</td>
      <td>60 – 95</td>
      <td>Wärmeverlust (&minus;18 bis &minus;30 W&middot;m<sup>&minus;2</sup>)</td>
      <td>Nur reine Außenlagen ohne Verdunkelungsauflage</td>
    </tr>
    <tr>
      <td>Versetztes Doppel-Labyrinth-Schirmsystem</td>
      <td>0,15 – 0,45 % (Konform)</td>
      <td>55 – 85</td>
      <td>Hohe Energieeinsparung über Kondensation am Glas</td>
      <td>Bestands-Venlo-Häuser mit zwei Schirmebenen</td>
    </tr>
    <tr>
      <td>Vertikale Mischlüftung / Luftschläuche (AVS)</td>
      <td>&lt; 0,30 % (Spaltfrei)</td>
      <td>70 – 110</td>
      <td>Gezielte Trockenluft-Zumischung (5–12 m<sup>3</sup>&middot;m<sup>&minus;2</sup>&middot;h<sup>&minus;1</sup>)</td>
      <td>Standard-LED-Betriebe in Stadtnähe</td>
    </tr>
    <tr>
      <td>Wärmepumpen-Entfeuchtung (LHR)</td>
      <td>&lt; 0,20 % (100 % geschlossen)</td>
      <td>110 – 160</td>
      <td>COP<sub>th</sub> 4,2 – 5,4 (0,68 kWh/kg H<sub>2</sub>O Rückgewinnung)</td>
      <td>Semi-Closed Venlo &amp; BMLEH/BLE-geförderte Neubauten</td>
    </tr>
  </tbody>
</table>
<p>Bei einem <strong>versetzten Doppel-Labyrinth-Schirm</strong> öffnen unterer und oberer Schirm (Vertikalabstand 25–35 cm) jeweils um 3 bis 4 % auf entgegengesetzten Binderseiten. Die feuchte Warmluft strömt horizontal durch den Zwischenraum zur kalten Dachfläche ab, während jedes aufwärts gerichtete Photon mindestens dreimal an mattschwarzen Oberflächen (Reflexionsgrad &lt; 0,05) absorbiert wird. Noch leistungsfähiger arbeiten spaltfreie Außenluft-Ansaugsysteme über Folienschläuche unter der Rinne oder geschlossene Wärmepumpen-Entfeuchter, die bei 100 % geschlossenem Schirm ein stabiles VPD von 0,55 bis 0,80 kPa halten und die Kondensationswärme direkt in das Heizungsnetz rückspeisen.</p>""",
            ),
            (
                "5. Ausfallsichere SPS-Schirm-Verriegelung (Fail-Safe Interlock) & Inbetriebnahme-Checkliste",
                """<p>Die technische Ursache vieler Lichtimmissions-Zwischenfälle liegt in getrennten Zeitprogrammen: Klimacomputer steuern Schirmantriebe und LED-Schütze oft ohne harte Rückmelde-Verriegelung. Löst während der Inbetriebnahme oder im Winterbetrieb ein Motorschutzschalter aus, reißt ein Zugdraht oder klemmt eine Zahnstange bei 85 % Schließgrad, bleiben die LED-Leuchten unter voller Last eingeschaltet.</p>
<div class="formula-box">
  LED_FREIGABE = (SONNENHOEHE &gt; &minus;2,0&deg;) ODER [ ENDSCHALTER_DACH_ZU UND ENDSCHALTER_GIEBEL_ZU UND (POS &ge; 99,5%) UND (STOERUNG == 0) ]
</div>
<ul>
  <li><strong>Redundante Hardware-Endschalter statt Laufzeitschätzung:</strong> Jedes Schirmfeld (Dach und Giebel) muss mit physischen induktiven Näherungsschaltern ausgestattet werden, die in Reihe auf das 0–10-V- bzw. DALI-Freigaberelais der LED-Treiber wirken. Öffnet ein Feld nachts unter 99,5 %, dimmen die Leuchten automatisch binnen 10 Sekunden auf 0 %.</li>
  <li><strong>Trocken-Inbetriebnahme bei Tageslicht:</strong> Neue Belichtungs- und Schirmanlagen sind grundsätzlich mindestens 30 Minuten vor Sonnenuntergang im Trockentest vollständig zu schließen, von innen bei ausgeschalteter Hallenbeleuchtung auf Lichtspalte an Stützen, Rinnen und Giebelecken zu prüfen und erst nach 120 Sekunden stabiler Endschalter-Meldung weich hochzudimmen.</li>
  <li><strong>Dachraum-Photodioden-Wächter:</strong> Ein wetterfester Lux- oder Photodiodensensor im dunklen Raum zwischen Verdunkelungsschirm und Dachglas erkennt jeden unerwarteten Lichtaustritt (&gt; 15 lx) binnen Sekunden, reduziert die LED-Leistung automatisch auf 5 % Standby und meldet sofort eine Alarmmeldung an die Betriebsleitung.</li>
  <li><strong>Frost- und Drehmomentüberwachung im Winter:</strong> Bei Außentemperaturen unter &minus;5 &deg;C verhindert eine 20-minütige Vorwärmung des oberen Wachstumsrohrs (+4 &deg;C) vor dem Schirmfahren das Anfrieren von Kondenswasser an Führungsschienen; Frequenzumrichter überwachen den Motorstrom (&Delta;<em>I</em> &gt; 120 %) zur Früherkennung mechanischer Blockaden.</li>
</ul>""",
            ),
            (
                "6. Wirtschaftlichkeit, Energieeinsparung & BMLEH / BLE-Förderfähigkeit",
                """<p>Die Nachrüstung oder Erstausstattung eines 2,0-Hektar-Venlo-Gewächshauses mit BImSchG-konformer 99,5-%-Verdunkelung und spaltfreier Entfeuchtung erfordert Investitionen von rund 32 bis 54 &euro;&middot;m<sup>&minus;2</sup> (640.000 bis 1.080.000 &euro;). Dem stehen jedoch drei substanzielle Ertrags- und Schutzfaktoren gegenüber: Erstens reduziert die Kombination aus aluminisiertem Verdunkelungs- und Energieschirm den nächtlichen Winterwärmebedarf um 38 bis 52 % (Einsparung von 9–14 m<sup>3</sup> Erdgasäquivalent&middot;m<sup>&minus;2</sup>&middot;a<sup>&minus;1</sup> bzw. 7,80–11,50 &euro;&middot;m<sup>&minus;2</sup>&middot;a<sup>&minus;1</sup> bei Ende-2026-Energie- und CO<sub>2</sub>-Preisen).</p>
<p>Zweitens sind hocheffiziente Mehrfach-Schirmsysteme und Wärmerückgewinnungs-Entfeuchter im Rahmen des <strong>BMLEH/BLE-Bundesprogramms Energieeffizienz</strong> (bis 30–40 % Investitionszuschuss bei nachgewiesener CO<sub>2</sub>-Einsparung) sowie ergänzender Landesprogramme wie <strong>BaySL / BayAFP</strong> förderfähig (wobei die turnusgemäße Bundeskassen-Auszahlungspause Mitte Dezember bis Mitte Januar bei der Liquiditätsplanung einzuplanen ist). Drittens verhindert eine ausfallsichere Schirm-Verriegelung behördliche Belichtungsverbote in der margenstarken Wintervermarktung und sichert so den Kulturdeckungsbeitrag dauerhaft ab.</p>
<p>In der betriebswirtschaftlichen Teil-III-Kalkulation der deutschen Gärtnermeisterprüfung (GartMstrV) lässt sich dieser Schutzeffekt präzise über eine Sensitivitätsrechnung auf Ebene des Quadratmeter-Deckungsbeitrags abbilden: Bei einer typischen Winter-Salatgurkenkultur mit einer Ertragsleistung von 45 bis 55 Stück pro Quadratmeter im Zeitraum November bis Februar und einem Großhandelspreis von 0,85 bis 1,15 Euro pro Stück führt bereits eine zehntägige Zwangspause der Assimilationsbelichtung zu einem irreversiblen Blüten- und Fruchtansatzverlust von 15 bis 22 Prozent in den darauffolgenden zwei Erntewochen. Der entgangene Umsatz liegt bei 6,50 bis 11,00 Euro je Quadratmeter, während die fixen Heiz-, Substrat- und Personalkosten unverändert weiterlaufen.</p>
<p>Gleichzeitig steigt die energetische Effizienz des Gesamtsystems durch die intelligente Verknüpfung von Verdunkelungsschirm, Schichtenspeicher und Wärmepumpe deutlich an. Wenn die im geschlossenen Kulturraum durch LED-Abwärme und Pflanzentranspiration anfallende latente Enthalpie über geschlossene Entfeuchtungsregister zurückgewonnen wird, sinkt der primäre Kesselbedarf in den kritischen Morgenstunden zwischen 03:00 und 07:00 Uhr um bis zu 45 Prozent. Gleichzeitig bleibt das Mikroklima rund um die jungen Fruchtknoten und Blattspitzen homogen, weil kalte Fallluftströme aus dem ungeheizten Dachraum vollständig unterbunden werden. Für moderne Betriebe im fränkischen Knoblauchsland und am Niederrhein verbindet ein vollständig verriegeltes, spaltfreies Verdunkelungs- und Entfeuchtungskonzept damit drei zentrale unternehmerische Ziele in einer einzigen baulichen Maßnahme: rechtssichere Einhaltung aller kommunalen Lichtimmissionsauflagen nach BImSchG, maximale Brennstoff- und CO<sub>2</sub>-Einsparung nach DIN V 18599 sowie dauerhaft hohe Fruchtqualität ohne Botrytis- und Kalziummangel-Ausfälle.</p>
<p>Bei der laufenden Wartung im Produktionsalltag sollten Betriebsleiter zudem ein festes monatliches Prüfprotokoll im Wartungsbuch dokumentieren: Sichtprüfung aller Giebel- und Rinnen-Bürstendichtungen auf mechanischen Abrieb, Funktionsprobe der induktiven Endschalter im manuellen Testmodus vor jeder Kältewelle, Kalibrierung des Dachraum-Photodiodensensors auf die 15-Lux-Alarmschwelle sowie Kontrolle der Schirm-Zugdrähte und Rutschkupplungen auf gleichmäßigen Anpressdruck. Diese dokumentierte Eigenüberwachung stärkt im Falle einer Rückfrage durch das kommunale Umweltamt oder die Polizeiinspektion unmittelbar die Rechtssicherheit des Betriebs und verkürzt jede behördliche Vor-Ort-Prüfung auf wenige Minuten.</p>""",
            ),
        ],
        "faqs": [
            (
                "Warum verursacht bereits ein 15-minütiger Ausfall der Verdunkelungsschirme einen weithin sichtbaren rosa-violetten Himmel?",
                "Moderne Gurken- und Tomaten-LEDs liefern 220–340 &mu;mol&middot;m&minus;2&middot;s&minus;1 in schmalen 450-nm-Blau- und 660-nm-Rot-Peaks. Über weiße Bodenfolie (&rho; &approx; 0,82) und Bestand reflektiert, entweichen ohne Schirm 50–95 kW optische Strahlung pro Hektar. Bei tiefer Winterbewölkung (300–600 m) und starker &lambda;&minus;4-Blaustreuung entsteht ein 10–25 km weit sichtbarer Magenta-Lichtschein.",
            ),
            (
                "Wie lässt sich unter einem 99,5 % geschlossenen Verdunkelungsschirm ohne BImSchG-Verstoß entfeuchten?",
                "Statt eines offenen Einzelschirm-Feuchtespalts (der den Lichtaustritt sofort auf 6–9 % erhöht) nutzt man entweder ein versetztes Doppel-Labyrinth-Schirmsystem (&gt;99,6 % Lichtdämpfung), spaltfreie Außenluft-Mischschläuche (AVS) unter der Rinne oder geschlossene Wärmepumpen-Entfeuchter mit latenter Wärmerückgewinnung (COP 4,2–5,4).",
            ),
            (
                "Welche technische Schutzmaßnahme verhindert versehentliche Lichtemissionen bei der Winter-Inbetriebnahme?",
                "Eine harte SPS-Verriegelung über physische induktive Endschalter an allen Dach- und Giebelschirmen in Reihe mit dem LED-Freigaberelais, ergänzt durch eine Dachraum-Photodiode über dem Schirm, die bei &gt;15 lx binnen 10 Sekunden automatisch auf 5 % abdimmt.",
            ),
        ],
        "references": [
            "Bund/Länder-Arbeitsgemeinschaft für Immissionsschutz (LAI): Hinweise zur Messung, Beurteilung und Minderung von Lichtimmissionen (BImSchG &sect;&sect; 3, 22).",
            "Wageningen University & Research (WUR) Greenhouse Horticulture: Energieschirm- und Verdunkelungs-Thermodynamik, Feuchtetransport und Lichtemissionsschutz (2023–2026).",
            "BMLEH / BLE / FNR: Bundesprogramm zur Steigerung der Energieeffizienz und CO2-Einsparung in Landwirtschaft und Gartenbau (Förderrichtlinie 2026).",
            "DIN V 18599 / CIE 150:2017: Begrenzung störender Lichtimmissionen aus Außen- und Unterglas-Beleuchtungsanlagen.",
        ],
    },
    {
        "lang": "ja",
        "rel_path": "articles/ja/article-99-venlo-led-assimilation-light-abatement-blackout-screen-bimschg-moisture-gapping-jp.html",
        "domain_hint": "lighting led blackout screen bimschg thermodynamics dehumidification venlo",
        "title": "フェンロー温室 LED 補光・遮光カーテン光害対策と BImSchG 熱力学 | Inwoovation",
        "meta_desc": "大型フェンロー温室における赤青 LED 補光の上向き光漏洩物理、99% 以上暗幕スクリーンの熱・湿気トラップ、ドイツ BImSchG / LAI 基準、除湿ギャップ代替技術および PLC フェイルセーフ制御を詳解。",
        "short_breadcrumb": "Vol. 99: LED 補光・暗幕スクリーンと光害対策",
        "badge": "🇯🇵 施設園芸工学・環境規制モノグラフ · Vol. 99",
        "h1": "フェンロー型温室における LED 補光の光害防止、暗幕スクリーン熱力学および BImSchG 適合除湿制御",
        "reading_time": "16 分",
        "sections": [
            (
                "1. 高強度赤青 LED 補光における上向きスカイグロー（光漏洩）の光学物理",
                """<p>ドイツ・ニュルンベルク近郊の Knoblauchsland（クノブラウフスラント）やオランダ Westland などの都市近郊型フェンロー（Venlo）ガラス温室では、冬季のキュウリおよびトマトの高軒高栽培（high-wire cultivation）において、発光効率 3.4 – 3.8 &mu;mol&middot;J<sup>&minus;1</sup> の赤青 LED トップライトおよび株間補光（interlighting）を 220 – 340 &mu;mol&middot;m<sup>&minus;2</sup>&middot;s<sup>&minus;1</sup> の強度で導入しています。日没後の夜間（16:30 – 23:00 CET）や早朝（02:00 – 07:00 CET）に補光運転を行う際、水平屋根面および妻面の自動暗幕スクリーン（blackout screen）に一時的な機械・電気故障が発生すると、低層雲に反射した強烈なマゼンタ〜紫色の光柱が半径 10 – 25 km 圏内へ拡散します。</p>
<p>実際に 2026 年 12 月、ドイツ・フュルト（Fürth）の Knoblauchsland にある商業キュウリ温室での LED 補光試運転において、自動暗幕スクリーンの一時的な誤作動により約 15 分間遮光が途絶え、警察検査および修理完了までの補光停止に至った事例が報告されています。現代の商業 CEA において、ドイツ連邦イミシオン防止法（BImSchG &sect;&sect; 3, 22）およびオランダ環境活動令（Bal）に準拠した光害対策は、栽培稼働率そのものを左右する必須のエンジニアリング要件です。</p>
<div class="formula-box">
  &Phi;<sub>up,emit</sub> = &Phi;<sub>LED</sub> &middot; [ &rho;<sub>canopy</sub> &middot; (1 &minus; &tau;<sub>can</sub>) + &rho;<sub>floor</sub> &middot; &tau;<sub>can</sub> + f<sub>up,direct</sub> ] &middot; (1 &minus; &eta;<sub>screen</sub>) &middot; &tau;<sub>glass</sub>(&theta;)
</div>
<p>下方指向性の高い LED 器具（直接上方漏洩 <em>f</em><sub>up,direct</sub> &lt; 0.02）であっても、温室床面の高反射白色マルチシート（拡散反射率 &rho;<sub>floor</sub> = 0.78 – 0.86）および作物群落（450 nm 青・660 nm 赤で &rho;<sub>canopy</sub> = 0.06 – 0.09、730 nm 遠赤色で 0.42 – 0.50）からの反射光は膨大です。スクリーン開放状態（&eta;<sub>screen</sub> = 0）かつ低鉄ガラス（&tau;<sub>glass</sub> = 0.89 – 0.91）の下では、1.0 ha あたり 280 &mu;mol&middot;m<sup>&minus;2</sup>&middot;s<sup>&minus;1</sup>（約 60 W<sub>PAR</sub>&middot;m<sup>&minus;2</sup>）の補光運転で約 50 – 95 kW の光学エネルギーが夜空へ放出されます。</p>
<p>さらに冬季の低層雲（雲底高度 300 – 600 m、アルベド 0.65 – 0.80）が存在すると、拡散反射により数 km 先の住宅地まで鉛直面照度 <em>E</em><sub>v</sub> が跳ね上がります。またレイリー散乱（Rayleigh scattering）は波長の 4 乗に反比例（&lambda;<sup>&minus;4</sup>）するため、450 nm の青色光は 660 nm の赤色光に比べて 1 光子あたり約 4.6 倍強く大気中で散乱され、視覚的コントラストの高いピンク〜紫色スカイグローを形成します。</p>""",
            ),
            (
                "2. 環境規制ベンチマーク：ドイツ BImSchG / LAI 光害指針 vs オランダ Bal 遮光義務",
                """<p>ドイツ（バイエルン州・NRW 州など）とオランダでは光害規制の法的構造が異なります。ドイツの BImSchG / LAI 光害ガイドライン（<em>Licht-Leitlinie</em>）は近隣住宅の窓面における鉛直面照度（<em>Raumaufhellung</em>, <em>E</em><sub>v</sub>）と心理的グレア（<em>Blendung</em>, <em>k</em> 係数）という受光点基準を採用する一方、オランダ Bal は発生源側での 98 % 以上の屋根・側面遮光率を義務付けています。実務上、都市近郊の最新 Venlo 温室では双方を満たす屋根 99.0 % 以上・側面 98.5 % 以上の遮光設計が標準となっています。</p>
<table class="eng-table">
  <thead>
    <tr>
      <th>規制・設計パラメータ (Parameter)</th>
      <th>ドイツ (BImSchG / LAI 指針)</th>
      <th>オランダ (Bal / 施設園芸基準)</th>
      <th>推奨エンジニアリング目標値 (Target)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>住宅地域 夜間上限 (22:00 – 06:00)</td>
      <td>鉛直照度 <em>E</em><sub>v</sub> &le; 1.0 lx (WA/WR) ・ グレア <em>k</em> &le; 32</td>
      <td>日没後 30 分〜日の出まで屋根面 98 % 以上遮光</td>
      <td>屋根面 &ge; 99.0 % ・ 妻面/側面 &ge; 98.5 % 遮光</td>
    </tr>
    <tr>
      <td>混合・農業近郊地域 (MI / MD / Knoblauchsland)</td>
      <td><em>E</em><sub>v</sub> &le; 1.0 lx (夜間) / &le; 3.0 lx (昼間 06:00 – 22:00)</td>
      <td>設置照度 &gt; 15,000 lx 時に側面 98 % 遮光義務</td>
      <td>器具の直接視認ゼロ + EPDM / ブラシ端面シール</td>
    </tr>
    <tr>
      <td>赤青狭帯域スペクトル特性 (450 nm + 660 nm)</td>
      <td>660 nm は視感度 <em>V</em>(&lambda;) = 0.061 だが色彩違和感で苦情発生</td>
      <td>HPS および LED 狭帯域補光に同一の遮光率を適用</td>
      <td>青色チャンネル (&gt; 5 %) は完全閉鎖確認後のみ点灯</td>
    </tr>
    <tr>
      <td>除湿ギャップ (Moisture Gapping) の可否</td>
      <td>受光点での照度・グレア基準厳守が絶対条件</td>
      <td>特定照度・時間帯のみ微小ギャップを条件付き容認</td>
      <td>二重ラビリンス暗幕または密閉型ヒートポンプ除湿</td>
    </tr>
  </tbody>
</table>
<p>特に重要な点は、660 nm 深赤色 LED は CIE 標準比視感度 <em>V</em>(&lambda;) が 0.061 と極めて低いため、一般的な照度計（lux meter）では 1.0 lx 未満を示していても、住民の視覚には鮮烈な紫紅色の異常発光として知覚されやすいことです。そのため、行政許可（<em>Baugenehmigung</em>）の段階からハードウェア・インターロック付きの 99 % 遮光システムを前提とした設計が不可欠です。</p>""",
            ),
            (
                "3. 暗幕スクリーン閉鎖時の熱力学：放射熱トラップと潜熱・湿度蓄積メカニズム",
                """<p>遮光率 99.5 – 99.9 % のアルミ蒸着＋黒色 PE 裏打ち暗幕スクリーン（目付 180 – 240 g&middot;m<sup>&minus;2</sup>、上面放射率 &epsilon;<sub>top</sub> &approx; 0.20）を完全閉鎖すると、温室の熱収支と水蒸気収支は劇的に変化します。高透湿型保温カーテン（透湿量 120 – 180 g&middot;m<sup>&minus;2</sup>&middot;h<sup>&minus;1</sup>）とは異なり、暗幕織物の水蒸気透過量は 20 – 35 g&middot;m<sup>&minus;2</sup>&middot;h<sup>&minus;1</sup> 以下まで急低下します。</p>
<div class="formula-box">
  q<sub>sens,net</sub> = P<sub>LED,elec</sub> &middot; (1 &minus; &eta;<sub>chem</sub>) &minus; &lambda;<sub>v</sub> &middot; E<sub>transp</sub> &minus; U<sub>roof+screen</sub> &middot; (T<sub>in</sub> &minus; T<sub>out</sub>)
</div>
<p>冬季キュウリ栽培で 280 &mu;mol&middot;m<sup>&minus;2</sup>&middot;s<sup>&minus;1</sup>（効率 3.6 &mu;mol&middot;J<sup>&minus;1</sup>）を照射する場合、電気入力は <em>P</em><sub>LED,elec</sub> = 77.8 W&middot;m<sup>&minus;2</sup> となり、光合成固定（5 – 7 %）を除く約 73 W&middot;m<sup>&minus;2</sup> が温室内熱負荷となります。一方、アルミ暗幕の閉鎖により屋根全体の熱貫流率は <em>U</em><sub>glass</sub> &approx; 6.2 W&middot;m<sup>&minus;2</sup>&middot;K<sup>&minus;1</sup> から <em>U</em><sub>eff</sub> &approx; 2.1 – 2.4 W&middot;m<sup>&minus;2</sup>&middot;K<sup>&minus;1</sup> へと 60 % 以上低下します。外気温が &minus;2 &deg;C〜+6 &deg;C の夜間では、屋根貫流熱損失が 38 – 55 W&middot;m<sup>&minus;2</sup> にとどまるため、+18〜+35 W&middot;m<sup>&minus;2</sup> の顕熱余剰が発生します。</p>
<p>さらに深刻なのが蒸散による潜熱・湿度トラップです。繁茂したキュウリ群落（LAI = 3.2 – 3.8）は補光下で気孔を開き、<em>E</em><sub>transp</sub> = 95 – 140 g<sub>H2O</sub>&middot;m<sup>&minus;2</sup>&middot;h<sup>&minus;1</sup>（潜熱換算 65 – 95 W&middot;m<sup>&minus;2</sup>）の水蒸気を放出します。暗幕が冷たい屋根ガラス面での自然結露除湿を遮断するため、室内相対湿度（RH）は 25 – 40 分以内に 76 % から 92 – 96 % へ急上昇し、VPD（飽差）が 0.25 kPa 未満へ崩壊します。これによりカルシウム転流阻害（チップバーン・尻腐れ）や灰色かび病（<em>Botrytis cinerea</em>）・べと病の感染リスクが急増します。</p>""",
            ),
            (
                "4. 除湿ギャップ（Moisture Gapping）の光学限界 vs 二重ラビリンス暗幕と潜熱回収除湿",
                """<p>従来、暗幕下の高湿度対策としてスクリーンを 2 – 5 % だけ開ける「除湿ギャップ（moisture gapping）」と天窓微開が併用されてきました。しかし光線追跡解析によると、赤青 LED 点灯下で単層暗幕にわずか 3 % のスリットを設けただけで、トラス梁やアルミ端材での鏡面反射により上向き光漏洩率は 0.4 % から 6.5 – 9.2 % へと 15 倍以上に急増します。</p>
<div class="formula-box">
  m&#775;<sub>H2O,gap</sub> = C<sub>d</sub> &middot; A<sub>gap</sub> &middot; &radic;( 2 &middot; &Delta;P<sub>stack</sub> / &rho;<sub>air</sub> ) &middot; (x<sub>in</sub> &minus; x<sub>attic</sub>) &nbsp;|&nbsp; &Delta;P<sub>stack</sub> = &rho;<sub>air</sub> &middot; g &middot; H<sub>eff</sub> &middot; (T<sub>in</sub> &minus; T<sub>attic</sub>) / T<sub>in</sub>
</div>
<table class="eng-table">
  <thead>
    <tr>
      <th>除湿・遮光アーキテクチャ (Architecture)</th>
      <th>上向き光漏洩率 (%)</th>
      <th>除湿能力 (g&middot;m<sup>&minus;2</sup>&middot;h<sup>&minus;1</sup>)</th>
      <th>熱回収・エネルギー効率 (COP)</th>
      <th>最適導入フィールド (Use Case)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>単層暗幕 + 3 % 除湿ギャップ</td>
      <td>6.5 – 9.2 % (規制不適合)</td>
      <td>60 – 95</td>
      <td>換気熱損失 (&minus;18 〜 &minus;30 W&middot;m<sup>&minus;2</sup>)</td>
      <td>夜間遮光規制のない純農村地域のみ</td>
    </tr>
    <tr>
      <td>二重千鳥ラビリンス暗幕 (Double-Baffle)</td>
      <td>0.15 – 0.45 % (適合)</td>
      <td>55 – 85</td>
      <td>屋根結露利用により高い保温維持</td>
      <td>2 段ワイヤー架設済み既存 Venlo 温室</td>
    </tr>
    <tr>
      <td>ガター下乾燥外気混合ダクト (AVS)</td>
      <td>&lt; 0.30 % (完全無ギャップ)</td>
      <td>70 – 110</td>
      <td>乾外気 5 – 12 m<sup>3</sup>&middot;m<sup>&minus;2</sup>&middot;h<sup>&minus;1</sup> の精密混合</td>
      <td>都市近郊の標準 LED 補光ハウス</td>
    </tr>
    <tr>
      <td>閉鎖型ヒートポンプ潜熱回収除湿 (LHR)</td>
      <td>&lt; 0.20 % (100 % 密閉)</td>
      <td>110 – 160</td>
      <td>COP<sub>th</sub> 4.2 – 5.4 (0.68 kWh/kg H<sub>2</sub>O 回収)</td>
      <td>半閉鎖型 Venlo ・ 補助金活用新規投資</td>
    </tr>
  </tbody>
</table>
<p><strong>二重千鳥ラビリンス暗幕</strong>では、垂直間隔 25 – 35 cm で配置した上下 2 層の遮光カーテンを南側と北側の反対端で各 3 – 4 % ずつずらして開放します。湿潤空気は水平プレナム層を通過して冷たい屋根面へ抜ける一方、上向き光子は艶消し黒色面（反射率 &lt; 0.05）で最低 3 回以上拡散吸収されるため、99.6 % 以上の光遮断率を維持できます。さらに閉鎖型ヒートポンプ除湿機（LHR）または栽培ガター下の有孔ダクト混合（AVS）を組み合わせれば、スクリーン完全密閉のまま VPD 0.55 – 0.80 kPa を安定維持しつつ、凝縮潜熱 65 – 85 W&middot;m<sup>&minus;2</sup> を低温暖房ループへ回収できます。</p>""",
            ),
            (
                "5. フェイルセーフ PLC 遮光インターロック制御と冬季試運転プロトコル",
                """<p>2026 年 12 月の Knoblauchsland 事例が示す最大の教訓は、環境制御コンピュータ上で「スクリーン開閉スケジュール」と「LED 点灯リレー」を独立運転させる設計の脆弱性です。スリップクラッチ摩耗、ラックピン破断、過負荷トリップ、あるいは試運転中の手動オーバーライドが起きた際、ハードウェア的なインターロックが無ければ LED がフル出力のまま夜空へ光を放出し続けます。</p>
<div class="formula-box">
  LED_ENABLE = (SOLAR_ELEV &gt; &minus;2.0&deg;) OR [ LIMIT_ROOF_CLOSED AND LIMIT_GABLE_CLOSED AND (SCREEN_POS &ge; 99.5%) AND (TORQUE_FAULT == 0) ]
</div>
<ul>
  <li><strong>運転時間推定の排除と物理近接スイッチ直列化：</strong> モーター秒数カウントのみに依存せず、全屋根・妻面駆動ベイに物理的な誘導型近接スイッチ（inductive limit switch）を配置し、LED 0 – 10 V / DALI 許可リレーへ直列接続します。1 ベイでも閉鎖率 99.5 % 未満へ逸脱すれば 10 秒以内に自動消灯します。</li>
  <li><strong>日没 30 分前のドライ試運転と 120 秒ホールド：</strong> 新設・季節再稼働時の LED テストは必ず日没 30 分前に暗幕を完全閉鎖し、屋内消灯状態で柱・ガター端部の光漏れを目視確認した上、全リミットスイッチが 120 秒連続閉鎖を保持した後にソフトスタート調光（0 – 100 %）を行います。</li>
  <li><strong>屋根裏フォトダイオード監視センサー（Attic Sentinel）：</strong> 暗幕カーテンと屋根ガラスの間の暗室空間に耐候性シリコンフォトダイオードを設置し、照度が 15 lx を超過した場合は 10 秒以内に LED を 5 % スタンバイへ自動減光し、管理者へ即時アラームを送信します。</li>
  <li><strong>厳冬期の凍結固着・過電流保護：</strong> 外気温 &minus;5 &deg;C 以下の夜間には、暗幕駆動 20 分前に上部成長管（grow pipe）を +4 &deg;C 予熱してワイヤー結露凍結を防止し、インバータ電流監視（&Delta;<em>I</em> &gt; 120 % 定格）でギア破損前に異常停止させます。</li>
</ul>""",
            ),
            (
                "6. 投資経済性（CAPEX / OPEX）およびドイツ BMLEH / BLE 省エネ補助金との統合",
                """<p>2.0 ha 規模の Venlo ガラス温室において、BImSchG 適合の 99.5 % 暗幕システムおよび無ギャップ除湿システムを導入する場合、総投資額（CAPEX）は 1 m<sup>2</sup> あたり &euro;32 – &euro;54（総額 &euro;640,000 – &euro;1,080,000）となります。しかしエネルギー削減効果と行政停止リスク回避を合算すると、投資回収期間は大きく短縮されます。</p>
<p>第一に、アルミ蒸着暗幕と二重保温スクリーンの併用により、冬季夜間の暖房負荷は 38 – 52 % 削減され（年間天然ガス換算 9 – 14 m<sup>3</sup>&middot;m<sup>&minus;2</sup> 節減）、2026 年末の欧州ガス価格（Dutch TTF 約 78 – 80 EUR&middot;MWh<sup>&minus;1</sup> + CO<sub>2</sub> 課金）基準で年間 &euro;7.80 – &euro;11.50&middot;m<sup>&minus;2</sup> の燃料費削減をもたらします。第二に、CO<sub>2</sub> 削減効果が実証された多層スクリーンおよび潜熱回収除湿設備は、ドイツ連邦食糧農業省（BMLEH / BLE）のエネルギー効率向上補助金（<em>Bundesprogramm Energieeffizienz</em>、最大 30 – 40 % 補助）やバイエルン州 <strong>BaySL / BayAFP</strong> の対象となります。第三に、高単価の冬季市場で行政による 10 日間の補光停止命令を回避するだけで &euro;12 – &euro;19&middot;m<sup>&minus;2</sup> の粗利損失を防げるため、フェイルセーフ光害防止システムは極めて高い投資収益率（ROI）を持つインフラ防衛投資となります。</p>
<p>実務の月次保守点検プロトコルとしては、以下の 4 項目を環境制御ログ（SCADA / PLC audit log）へ記録することが推奨されます： (1) 妻面・ガター端部の EPDM およびブラシ遮光シールの摩耗点検、 (2) 寒波到来前の全誘導型近接スイッチ（inductive end-stop switches）手動インターロック動作試験、 (3) 屋根裏フォトダイオード監視センサー（15 lx 閾値）のゼロ点校正および警報テスト、 (4) 駆動ワイヤー張力・スリップクラッチ・インバータ電流上限（120 % 定格）の定期検証。これにより BImSchG 法令遵守、DIN V 18599 省エネ性能、および灰色かび病ゼロの安定した冬季果実品質を同時に達成できます。</p>""",
            ),
        ],
        "faqs": [
            (
                "なぜ 15 分間の暗幕故障だけで都市全域から見えるピンク〜紫色のスカイグローが発生するのですか？",
                "高軒高キュウリ・トマト温室の LED 補光（220 – 340 &mu;mol&middot;m&minus;2&middot;s&minus;1）は 450 nm 青色と 660 nm 赤色の狭帯域ピークを持ち、白色床シート（反射率約 0.82）や葉面反射により 1 ha あたり 50 – 95 kW の光が屋根から放出されます。冬季低層雲（300 – 600 m）での拡散反射と &lambda;&minus;4 青色散乱が重なり、10 – 25 km 先まで鮮烈なマゼンタ光柱が視認されます。",
            ),
            (
                "BImSchG 光害基準を守りながら 99.5 % 密閉暗幕下の高湿度（低 VPD）をどう制御しますか？",
                "単層スクリーンに 3 % の除湿ギャップを開けると光漏洩率が 0.4 % から 6 – 9 % へ急増するため不適合となります。代替として、上下 2 層を逆側でずらして開く二重ラビリンス暗幕（遮光率 &gt; 99.6 %）、ガター下乾燥外気混合ダクト（AVS）、または凝縮潜熱（0.68 kWh/kg H2O）を回収する閉鎖型ヒートポンプ除湿機（LHR）を採用します。",
            ),
            (
                "試運転時の意図しない夜間光漏洩を機械的に防ぐ PLC インターロック設計とは？",
                "全屋根・妻面暗幕ベイに物理的な誘導型近接スイッチを設置して LED 0 – 10 V / DALI 許可リレーと直列接続し、閉鎖率 99.5 % 未満では夜間点灯をハードウェア遮断します。さらに暗幕と屋根ガラス間の屋根裏空間にフォトダイオード監視センサーを配置し、15 lx 超を検知したら 10 秒以内に 5 % スタンバイへ自動減光します。",
            ),
        ],
        "references": [
            "Bund/Länder-Arbeitsgemeinschaft für Immissionsschutz (LAI): Hinweise zur Messung, Beurteilung und Minderung von Lichtimmissionen (BImSchG &sect;&sect; 3, 22).",
            "Wageningen University & Research (WUR) Greenhouse Horticulture: Energy-Saving & Blackout Screen Thermodynamics, Moisture Transport & Skyglow Abatement (2023–2026).",
            "BMLEH / BLE / FNR: Bundesprogramm zur Steigerung der Energieeffizienz und CO2-Einsparung in Landwirtschaft und Gartenbau (2026).",
            "DIN V 18599 / CIE 150:2017: Guide on the Limitation of the Effects of Obtrusive Light from Outdoor Lighting Installations.",
        ],
    },
]


def main() -> int:
    for spec in SPECS:
        create_and_verify_monograph(spec)
    sync_all_article_hreflangs()
    print("🎉 [VOL. 99] Published & verified trilingual EN/DE/JA monographs cleanly!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
