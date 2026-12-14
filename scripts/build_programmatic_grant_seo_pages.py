#!/usr/bin/env python3
"""
Programmatic Static HTML SEO & AdSense Monetization Hub Generator (/grants/)
----------------------------------------------------------------------------
Transforms the 20-country / 260-grant statutory database (data/global_agri_subsidies.json)
and the 13-cluster x 8,760h = 113,880h ERA5 agro-climate dataset
(data/cluster_climate_subsidy_matrix.json) into 39 crawlable, indexable static HTML5 pages:
  - 1 Master Global Directory Hub: grants/index.html (with dual schema.org/Dataset JSON-LD)
  - 20 Country Statutory Grant & Climate ROI Pages (EN: US, DE, JP, KR, NL, CA, FR, ES, CH, IT,
    GB, AT, AU, BE, DK, SE, AE, FI, NZ, SG)
  - 3 High-CPC North American Regional / Utility Pages (California, Northeast NY/MA, Great Lakes)
  - 3 Native-Language Commercial Grower Landing Pages (DE Deutsch, JA 日本語, KO 한국어)
  - 12 High-CPC Flagship Statutory Program & Regional Walkthrough Guides (USDA REAP, CDFA SWEEP,
    NYSERDA CEA, German BLE 40%, Bavaria BaySL, Netherlands SDE++/MEI, UK DEFRA FETF/IFP,
    Switzerland KliK CO2, Canada Ontario SCAP/Save on Energy, Australia Victoria AgTech,
    France FranceAgriMer/CEE, Japan MAFF Heat-Pump ROI)

Enforces 100% compliance with H1-H22 (verify_site_integrity.py), G1-G6 (audit_portal_subservices.py),
and Rule 22 Zero-PII Air-Gap (verify_privacy_airgap.py).
"""
from __future__ import annotations

import html as html_lib
import json
import os
import re
import sys
from pathlib import Path
from typing import Any
from urllib.parse import urlencode

PORTAL_DIR = Path(__file__).resolve().parent.parent
HQ_DIR = PORTAL_DIR.parent.parent
GRANTS_DIR = PORTAL_DIR / "grants"
SUBSIDIES_JSON = PORTAL_DIR / "data" / "global_agri_subsidies.json"
CLIMATE_JSON = PORTAL_DIR / "data" / "cluster_climate_subsidy_matrix.json"

SITE_ORIGIN = "https://inwoovation.com/"
GA4_ID = "G-V4RYJBMEDE"
ADSENSE_ID = "ca-pub-8597809158257497"
HANGUL_RE = re.compile(r"[가-힣]+")
DOLLAR_AMOUNT_RE = re.compile(r"\$(\d)")

BOT_GUARD_JS = (
    "if ((function(){try{"
    "if(navigator.webdriver||/HeadlessChrome|PhantomJS|Lighthouse|PTST|bot|crawler|spider|slurp|facebookexternalhit|Bytespider|GPTBot|ClaudeBot/i.test(navigator.userAgent)"
    "||location.hostname==='localhost'||location.hostname==='127.0.0.1'"
    "||(window.outerWidth===0&&window.outerHeight===0)||window.innerHeight>=4000||screen.height>=4000"
    "||(screen.width===1366&&screen.height===1366)||(screen.width===800&&screen.height===600)"
    "||(/iPhone|iPod/i.test(navigator.userAgent)&&Math.max(screen.width,screen.height)>=1400)"
    "||(/Chrome\\//i.test(navigator.userAgent)&&!window.chrome)"
    "||(!navigator.languages||navigator.languages.length===0))return true;"
    "if(/X11;\\s*Linux/i.test(navigator.userAgent)&&!/Android/i.test(navigator.userAgent)){"
    "var c=document.createElement('canvas'),g=c.getContext('webgl')||c.getContext('experimental-webgl');"
    "if(g){var d=g.getExtension('WEBGL_debug_renderer_info');"
    "if(d&&/SwiftShader|llvmpipe|Mesa OffScreen|Software Rasterizer/i.test(String(g.getParameter(d.UNMASKED_RENDERER_WEBGL)||'')))return true;}}"
    "}catch(_e){}return false;})()) { window['ga-disable-G-V4RYJBMEDE'] = true; }"
)

CONSENT_JS = (
    "gtag('consent', 'default', {'ad_storage':'denied','ad_user_data':'denied','ad_personalization':'denied',"
    "'analytics_storage':'denied','wait_for_update':500,'region':['AT','BE','BG','HR','CY','CZ','DK','EE','FI',"
    "'FR','DE','GR','HU','IS','IE','IT','LV','LI','LT','LU','MT','NL','NO','PL','PT','RO','SK','SI','ES','SE','GB','CH']});"
    "try{var _c=localStorage.getItem('inw_gdpr_consent_v2');"
    "if(_c==='granted')gtag('consent','update',{'ad_storage':'granted','ad_user_data':'granted',"
    "'ad_personalization':'granted','analytics_storage':'granted'});}catch(_e){}"
)

SIMULATOR_CLUSTER_FALLBACKS: dict[str, str] = {
    "FR": "BE-VLG-MECHELEN",
    "ES": "IT-LOM-PO-VALLEY",
    "DK": "NL-ZH-WESTLAND",
    "SE": "NL-ZH-WESTLAND",
    "FI": "CA-ON-LEAMINGTON",
    "NZ": "AU-VIC-SHEPPARTON",
    "AE": "US-CA-SALINAS",
    "SG": "JP-08-TSUKUBA",
}

SYNTHETIC_CLIMATE_FALLBACKS: dict[str, dict[str, Any]] = {
    "FR": {
        "name": "Brittany (Finistère) – Loire – PACA Horticultural Belt (France)",
        "heatingDegreeHours19_5C": 58400.0,
        "coolingDegreeHours25C": 1620.0,
        "designTempMin99_6C": -3.8,
        "designTempMax99_6C": 33.4,
        "humidHeatingHours": 4120,
        "annualMeanDli": 28.4,
        "winterMinDli": 7.6,
        "thermalDemandMWhPerHa": 2040.0,
        "latentRecoverableMWhPerHa": 390.0,
        "currency": "EUR",
        "elecPrice": 0.17,
        "gasPrice": 0.082,
    },
    "ES": {
        "name": "Almería (Campo de Dalías) – Murcia Solar Greenhouse Belt (Spain)",
        "heatingDegreeHours19_5C": 18900.0,
        "coolingDegreeHours25C": 5420.0,
        "designTempMin99_6C": 4.2,
        "designTempMax99_6C": 37.8,
        "humidHeatingHours": 1980,
        "annualMeanDli": 41.2,
        "winterMinDli": 16.8,
        "thermalDemandMWhPerHa": 620.0,
        "latentRecoverableMWhPerHa": 215.0,
        "currency": "EUR",
        "elecPrice": 0.16,
        "gasPrice": 0.078,
    },
    "DK": {
        "name": "Odense (Funen) – Jutland Venlo Glasshouse Cluster (Denmark)",
        "heatingDegreeHours19_5C": 94200.0,
        "coolingDegreeHours25C": 290.0,
        "designTempMin99_6C": -9.4,
        "designTempMax99_6C": 27.6,
        "humidHeatingHours": 4890,
        "annualMeanDli": 22.6,
        "winterMinDli": 3.4,
        "thermalDemandMWhPerHa": 3240.0,
        "latentRecoverableMWhPerHa": 465.0,
        "currency": "DKK",
        "elecPrice": 1.15,
        "gasPrice": 0.62,
    },
    "SE": {
        "name": "Skåne (Helsingborg – Malmö) Controlled-Environment Cluster (Sweden)",
        "heatingDegreeHours19_5C": 98600.0,
        "coolingDegreeHours25C": 260.0,
        "designTempMin99_6C": -11.2,
        "designTempMax99_6C": 27.2,
        "humidHeatingHours": 4950,
        "annualMeanDli": 21.9,
        "winterMinDli": 3.1,
        "thermalDemandMWhPerHa": 3390.0,
        "latentRecoverableMWhPerHa": 472.0,
        "currency": "SEK",
        "elecPrice": 1.18,
        "gasPrice": 0.88,
    },
    "FI": {
        "name": "Närpes (Ostrobothnia) Year-Round LED Greenhouse Belt (Finland)",
        "heatingDegreeHours19_5C": 128400.0,
        "coolingDegreeHours25C": 140.0,
        "designTempMin99_6C": -21.5,
        "designTempMax99_6C": 25.8,
        "humidHeatingHours": 5320,
        "annualMeanDli": 19.4,
        "winterMinDli": 1.4,
        "thermalDemandMWhPerHa": 4380.0,
        "latentRecoverableMWhPerHa": 510.0,
        "currency": "EUR",
        "elecPrice": 0.11,
        "gasPrice": 0.085,
    },
    "NZ": {
        "name": "Pukekohe (Auckland) – Canterbury Glasshouse Belt (New Zealand)",
        "heatingDegreeHours19_5C": 41200.0,
        "coolingDegreeHours25C": 920.0,
        "designTempMin99_6C": 1.2,
        "designTempMax99_6C": 28.4,
        "humidHeatingHours": 3640,
        "annualMeanDli": 32.8,
        "winterMinDli": 12.1,
        "thermalDemandMWhPerHa": 1480.0,
        "latentRecoverableMWhPerHa": 340.0,
        "currency": "NZD",
        "elecPrice": 0.22,
        "gasPrice": 0.095,
    },
    "AE": {
        "name": "Abu Dhabi – Al Ain Positive-Pressure Desert CEA Zone (UAE)",
        "heatingDegreeHours19_5C": 2400.0,
        "coolingDegreeHours25C": 34800.0,
        "designTempMin99_6C": 10.4,
        "designTempMax99_6C": 46.2,
        "humidHeatingHours": 420,
        "annualMeanDli": 46.5,
        "winterMinDli": 28.4,
        "thermalDemandMWhPerHa": 110.0,
        "latentRecoverableMWhPerHa": 680.0,
        "currency": "AED",
        "elecPrice": 0.29,
        "gasPrice": 0.14,
    },
    "SG": {
        "name": "Lim Chu Kang Equatorial Multi-Tier Vertical & Sealed CEA Park (Singapore)",
        "heatingDegreeHours19_5C": 0.0,
        "coolingDegreeHours25C": 26900.0,
        "designTempMin99_6C": 23.2,
        "designTempMax99_6C": 34.1,
        "humidHeatingHours": 0,
        "annualMeanDli": 36.2,
        "winterMinDli": 31.5,
        "thermalDemandMWhPerHa": 0.0,
        "latentRecoverableMWhPerHa": 890.0,
        "currency": "SGD",
        "elecPrice": 0.27,
        "gasPrice": 0.12,
    },
}

PAGE_SPECS: list[dict[str, Any]] = [
    {
        "slug": "united-states-greenhouse-cea-grants-usda-reap-eqip.html",
        "lang": "en",
        "country": "US",
        "cluster_id": "US-CA-SALINAS",
        "flag": "🇺🇸",
        "short_label": "United States (Federal + 50 States)",
        "title": "US Commercial Greenhouse & CEA Grants: USDA REAP, EQIP & State Rebates | Inwoovation",
        "h1": "United States Commercial Greenhouse, Heat-Pump & CEA Subsidy Guide (USDA REAP, EQIP & Utility Rebates)",
        "meta_desc": "Complete statutory guide to 110 verified US greenhouse, CEA, solar, heat-pump & irrigation grants: USDA REAP (up to 50%), NRCS EQIP, CDFA SWEEP & utility LED rebates.",
        "focus_keywords": "USDA REAP greenhouse grant, NRCS EQIP controlled environment agriculture, commercial greenhouse LED rebates USA, agricultural heat pump tax credit",
        "default_capex": 480000,
        "default_grant_pct": 50,
        "default_savings": 96000,
        "currency_code": "USD",
        "climate_link": "/climate/salinas-valley-california-salad-bowl-guide.html",
        "tool_link": "/tools/regional-climate-subsidy-capex-payback-simulator.html",
        "article_link": "/articles/article-72-semi-closed-greenhouse-mollier-psychrometrics-latent-heat.html",
    },
    {
        "slug": "california-greenhouse-grants-cdfa-sweep-reap-pge-sce.html",
        "lang": "en",
        "country": "US",
        "region_prefix": ("US-CA", "US-FED"),
        "cluster_id": "US-CA-SALINAS",
        "flag": "🌴",
        "short_label": "California (CDFA SWEEP + PG&E/SCE + REAP)",
        "title": "California Greenhouse & Ag Grants: CDFA SWEEP, Healthy Soils & USDA REAP | Inwoovation",
        "h1": "California Commercial Greenhouse, Drip Telemetry & CEA Energy Grants (CDFA SWEEP, PG&E/SCE & USDA REAP)",
        "meta_desc": "Stackable California agricultural grants for commercial greenhouses & nurseries: CDFA SWEEP water-energy grants, PG&E/SCE/SDG&E horticultural LED rebates & USDA REAP.",
        "focus_keywords": "CDFA SWEEP grant greenhouse, California agricultural energy rebates PG&E SCE, Salinas Oxnard Carpinteria greenhouse subsidies, USDA REAP California",
        "default_capex": 420000,
        "default_grant_pct": 60,
        "default_savings": 92000,
        "currency_code": "USD",
        "climate_link": "/climate/salinas-valley-california-salad-bowl-guide.html",
        "tool_link": "/tools/evapotranspiration-penman-monteith-calculator.html",
        "article_link": "/articles/article-73-closed-loop-nutrient-recirculation-davies-ion-balance.html",
    },
    {
        "slug": "new-york-northeast-nyserda-masssave-cea-led-rebates.html",
        "lang": "en",
        "country": "US",
        "region_prefix": ("US-NY", "US-MA", "US-PA", "US-NJ", "US-VT", "US-ME", "US-CT", "US-MD", "US-VA", "US-FED"),
        "cluster_id": "US-NY-UPSTATE",
        "flag": "🗽",
        "short_label": "Northeast USA (NYSERDA + Mass Save + REAP)",
        "title": "New York & Northeast CEA Greenhouse Grants: NYSERDA, Mass Save & REAP | Inwoovation",
        "h1": "New York & Northeast US Commercial Greenhouse LED, Heat-Pump & Thermal Screen Rebates (NYSERDA & Mass Save)",
        "meta_desc": "Verified Northeast US CEA & commercial greenhouse incentives across NY, MA, PA, NJ, VT & VA: NYSERDA agriculture rebates, Mass Save DLC LED incentives & USDA REAP.",
        "focus_keywords": "NYSERDA greenhouse rebate, Mass Save horticultural LED lighting incentive, Northeast commercial greenhouse heat pump grant, USDA REAP New York",
        "default_capex": 520000,
        "default_grant_pct": 50,
        "default_savings": 112000,
        "currency_code": "USD",
        "climate_link": "/climate/leamington-ontario-canada-greenhouse-guide.html",
        "tool_link": "/tools/greenhouse-heating-load-thermal-screen-calculator.html",
        "article_link": "/articles/article-26-greenhouse-heating-load-din-v-18599.html",
    },
    {
        "slug": "midwest-great-lakes-greenhouse-utility-rebates-ohio-michigan.html",
        "lang": "en",
        "country": "US",
        "region_prefix": ("US-OH", "US-MI", "US-IL", "US-IN", "US-WI", "US-MN", "US-IA", "US-MO", "US-FED"),
        "cluster_id": "US-NY-UPSTATE",
        "flag": "🌾",
        "short_label": "Midwest & Great Lakes (OH · MI · IL · WI · MN)",
        "title": "Midwest Commercial Greenhouse Grants & Utility Rebates (OH, MI, IL, WI) | Inwoovation",
        "h1": "Midwest & Great Lakes Commercial Greenhouse Heating, Thermal Curtain & DLC LED Rebates (OH, MI, IL, WI, MN, IA)",
        "meta_desc": "High-heating-load Midwest & Great Lakes greenhouse grants across Ohio, Michigan, Illinois, Wisconsin, Minnesota & Iowa: Consumers Energy, DTE, ComEd, Focus on Energy & REAP.",
        "focus_keywords": "Michigan greenhouse utility rebates Consumers Energy DTE, Ohio greenhouse grants H2Ohio REAP, Focus on Energy Wisconsin horticulture, Illinois ComEd CEA LED rebate",
        "default_capex": 550000,
        "default_grant_pct": 45,
        "default_savings": 118000,
        "currency_code": "USD",
        "climate_link": "/climate/leamington-ontario-canada-greenhouse-guide.html",
        "tool_link": "/tools/greenhouse-heating-load-thermal-screen-calculator.html",
        "article_link": "/articles/article-02-dli-vertical-farming.html",
    },
    {
        "slug": "germany-greenhouse-heat-pump-grants-ble-bavaria-nrw.html",
        "lang": "en",
        "country": "DE",
        "cluster_id": "DE-BY-KNOBLAUCHSLAND",
        "flag": "🇩🇪",
        "short_label": "Germany (BLE Federal + 16 Bundesländer)",
        "title": "Germany Commercial Greenhouse Grants: BLE 40%, Bavaria BaySL & NRW | Inwoovation",
        "h1": "Germany Commercial Greenhouse, Heat-Pump & Horticultural Subsidy Guide (BLE Federal Energy Program & 16 Länder)",
        "meta_desc": "39 verified German horticultural & Venlo glasshouse grants: Federal BLE Energy Efficiency (up to 40–55%), Rentenbank, Bavarian BaySL/KULAP, LWK NRW & Meister AFBG.",
        "focus_keywords": "Germany greenhouse energy grant BLE, Bundesprogramm Energieeffizienz Gartenbau, Bavarian horticulture subsidy StMELF, Rentenbank greenhouse heat pump",
        "default_capex": 600000,
        "default_grant_pct": 40,
        "default_savings": 124000,
        "currency_code": "EUR",
        "climate_link": "/climate/nuernberg-knoblauchsland-bavaria-greenhouse-climate-guide.html",
        "tool_link": "/tools/eu-greenhouse-energy-hofnachfolge-roi-simulator.html",
        "article_link": "/articles/article-26-greenhouse-heating-load-din-v-18599.html",
        "alt_lang": ("de", "foerderung-gewaechshaus-waermepumpe-deutschland-ble-bayern.html"),
    },
    {
        "slug": "foerderung-gewaechshaus-waermepumpe-deutschland-ble-bayern.html",
        "lang": "de",
        "country": "DE",
        "cluster_id": "DE-BY-KNOBLAUCHSLAND",
        "flag": "🇩🇪",
        "short_label": "Deutschland (Deutsch: BLE · Bayern · NRW · AFBG)",
        "title": "Förderung Gewächshaus, Wärmepumpe & Energieschirm (BLE, Bayern, NRW) | Inwoovation",
        "h1": "Staatliche Förderung für Gewächshaus, Wärmepumpe, Energieschirm & Gartenbau in Deutschland (BLE, Bayern, NRW & Rentenbank)",
        "meta_desc": "Alle 39 geprüften Förderprogramme im deutschen Erwerbsgartenbau: BLE Bundesprogramm Energieeffizienz (bis 40 %), BaySL Bayern, LWK NRW, Rentenbank & Aufstiegs-BAföG.",
        "focus_keywords": "Förderung Gewächshaus Wärmepumpe, BLE Bundesprogramm Energieeffizienz Gartenbau, Energieschirm Zuschuss Bayern BaySL, Gärtnermeister Förderung AFBG",
        "default_capex": 600000,
        "default_grant_pct": 40,
        "default_savings": 124000,
        "currency_code": "EUR",
        "climate_link": "/climate/nuernberg-knoblauchsland-bavaria-greenhouse-climate-guide.html",
        "tool_link": "/tools/eu-greenhouse-energy-hofnachfolge-roi-simulator.html",
        "article_link": "/articles/de/article-81-waermepumpen-entfeuchtung-latente-enthalpierueckgewinnung-foerdermittel-amortisation.html",
        "alt_lang": ("en", "germany-greenhouse-heat-pump-grants-ble-bavaria-nrw.html"),
    },
    {
        "slug": "netherlands-glastuinbouw-sde-plus-plus-mei-grants.html",
        "lang": "en",
        "country": "NL",
        "cluster_id": "NL-ZH-WESTLAND",
        "flag": "🇳🇱",
        "short_label": "Netherlands (RVO SDE++ · MEI · EIA · EG)",
        "title": "Netherlands Greenhouse Subsidies: RVO SDE++, MEI, EG & EIA Tax Relief | Inwoovation",
        "h1": "Netherlands Glastuinbouw Subsidies & Tax Incentives (RVO SDE++, MEI, Kas als Energiebron & EIA 40%)",
        "meta_desc": "14 verified Dutch Venlo glasshouse & Glastuinbouw grants via RVO: SDE++ geothermal/heat-pump feed-in, MEI screen/LED capital grants, EG & EIA 40% tax deduction.",
        "focus_keywords": "Netherlands greenhouse subsidies RVO, MEI subsidie glastuinbouw, SDE++ geothermal greenhouse Westland, EIA energie-investeringsaftrek glastuinbouw",
        "default_capex": 750000,
        "default_grant_pct": 40,
        "default_savings": 148000,
        "currency_code": "EUR",
        "climate_link": "/climate/westland-netherlands-greenhouse-climate-guide.html",
        "tool_link": "/tools/venlocad-3d.html",
        "article_link": "/articles/article-72-semi-closed-greenhouse-mollier-psychrometrics-latent-heat.html",
    },
    {
        "slug": "uk-defra-fetf-greenhouse-horticulture-automation-grants.html",
        "lang": "en",
        "country": "GB",
        "cluster_id": "GB-ENG-THANET",
        "flag": "🇬🇧",
        "short_label": "United Kingdom (DEFRA FETF · Improving Farm Productivity)",
        "title": "UK Commercial Greenhouse & Horticulture Grants: DEFRA FETF & Automation | Inwoovation",
        "h1": "United Kingdom Protected Horticulture & Greenhouse Grants (DEFRA Farming Equipment & Improving Farm Productivity)",
        "meta_desc": "Verified UK DEFRA & Scottish/Welsh horticultural capital grants: Farming Equipment and Technology Fund (FETF), Improving Farm Productivity solar/robotics & IETF.",
        "focus_keywords": "DEFRA greenhouse grant UK, Farming Equipment and Technology Fund horticulture, Improving Farm Productivity grant glasshouse, UK CEA automation subsidy",
        "default_capex": 450000,
        "default_grant_pct": 40,
        "default_savings": 94000,
        "currency_code": "GBP",
        "climate_link": "/climate/westland-netherlands-greenhouse-climate-guide.html",
        "tool_link": "/tools/regional-climate-subsidy-capex-payback-simulator.html",
        "article_link": "/articles/article-43-greenhouse-structural-standards-en13031.html",
    },
    {
        "slug": "switzerland-klik-gewaechshaus-decarbonization-grants.html",
        "lang": "en",
        "country": "CH",
        "cluster_id": "CH-TG-BODENSEE",
        "flag": "🇨🇭",
        "short_label": "Switzerland (Stiftung KliK · AgroCleanTech · BLW)",
        "title": "Switzerland Greenhouse Fossil-Free Grants: Stiftung KliK & BLW Credits | Inwoovation",
        "h1": "Switzerland Commercial Greenhouse Decarbonization Subsidies (Stiftung KliK Fossil-Free Heating, BLW & Cantonal Grants)",
        "meta_desc": "5 verified Swiss protected-horticulture grants in CHF: Stiftung KliK carbon-offset heat-pump funding, BLW Strukturverbesserungen, AgroCleanTech & cantonal energy rebates.",
        "focus_keywords": "Stiftung KliK Gewächshaus Schweiz, Swiss greenhouse heat pump subsidy CHF, BLW Strukturverbesserungen Gemüsebau, fossil-free glasshouse Switzerland",
        "default_capex": 680000,
        "default_grant_pct": 45,
        "default_savings": 138000,
        "currency_code": "CHF",
        "climate_link": "/climate/nuernberg-knoblauchsland-bavaria-greenhouse-climate-guide.html",
        "tool_link": "/tools/regional-climate-subsidy-capex-payback-simulator.html",
        "article_link": "/articles/article-26-greenhouse-heating-load-din-v-18599.html",
    },
    {
        "slug": "austria-ama-aws-glashaus-waermepumpe-grants.html",
        "lang": "en",
        "country": "AT",
        "cluster_id": "AT-W-SIMMERING",
        "flag": "🇦🇹",
        "short_label": "Austria (AMA Invest · KPC Umweltförderung)",
        "title": "Austria Commercial Glasshouse Grants: AMA GAP Invest & KPC Heat Pumps | Inwoovation",
        "h1": "Austria Commercial Glasshouse & Protected Horticulture Subsidies (AMA Investitionsförderung & KPC Decarbonization)",
        "meta_desc": "4 verified Austrian horticultural grants for Wien-Simmering, Marchfeld & Styria: AMA GAP 73-01 glasshouse modernization, KPC fossil boiler replacement & AWS green loans.",
        "focus_keywords": "AMA Investitionsförderung Gartenbau Österreich, Glashaus Wärmepumpe Förderung KPC, Wien Simmering Marchfeld Gewächshaus Zuschuss",
        "default_capex": 560000,
        "default_grant_pct": 40,
        "default_savings": 115000,
        "currency_code": "EUR",
        "climate_link": "/climate/nuernberg-knoblauchsland-bavaria-greenhouse-climate-guide.html",
        "tool_link": "/tools/eu-greenhouse-energy-hofnachfolge-roi-simulator.html",
        "article_link": "/articles/article-26-greenhouse-heating-load-din-v-18599.html",
    },
    {
        "slug": "belgium-flanders-vlif-glastuinbouw-chp-heat-pump-grants.html",
        "lang": "en",
        "country": "BE",
        "cluster_id": "BE-VLG-MECHELEN",
        "flag": "🇧🇪",
        "short_label": "Belgium (Flanders VLIF · VLAIO Green Heat)",
        "title": "Belgium Flanders Greenhouse Grants: VLIF Glastuinbouw & VLAIO Heat | Inwoovation",
        "h1": "Belgium (Flanders & Wallonia) Commercial Glasshouse Subsidies: VLIF Productive Investments & VLAIO Green Heat",
        "meta_desc": "Verified Belgian protected-horticulture capital grants for Mechelen, Hoogstraten & Roeselare: Flanders VLIF up to 40% (50% young growers), VLAIO & Wallonia ADISA.",
        "focus_keywords": "VLIF steun glastuinbouw Vlaanderen, VLAIO groene warmte serre, Belgium greenhouse LED thermal screen subsidy",
        "default_capex": 620000,
        "default_grant_pct": 40,
        "default_savings": 126000,
        "currency_code": "EUR",
        "climate_link": "/climate/westland-netherlands-greenhouse-climate-guide.html",
        "tool_link": "/tools/venlocad-3d.html",
        "article_link": "/articles/article-28-greenhouse-co2-enrichment-economics.html",
    },
    {
        "slug": "france-franceagrimer-serre-heat-pump-cee-grants.html",
        "lang": "en",
        "country": "FR",
        "cluster_id": None,
        "flag": "🇫🇷",
        "short_label": "France (FranceAgriMer · ADEME · CEE Agri)",
        "title": "France Commercial Greenhouse Subsidies: FranceAgriMer, ADEME & CEE | Inwoovation",
        "h1": "France Protected Horticulture & Serre Decarbonization Subsidies (FranceAgriMer, ADEME Fonds Chaleur & CEE Certificates)",
        "meta_desc": "8 verified French greenhouse & maraîchage sous serre grants: FranceAgriMer Plan de Souveraineté, ADEME Fonds Chaleur biomass/geothermal & CEE thermal screen premiums.",
        "focus_keywords": "subvention serre agricole FranceAgriMer, ADEME Fonds Chaleur serre maraîchère, Certificats d'Économies d'Énergie écran thermique serre",
        "default_capex": 580000,
        "default_grant_pct": 40,
        "default_savings": 108000,
        "currency_code": "EUR",
        "climate_link": "/climate/brittany-finistere-france-tomato-cluster-guide.html",
        "tool_link": "/tools/greenhouse-heating-load-thermal-screen-calculator.html",
        "article_link": "/articles/article-26-greenhouse-heating-load-din-v-18599.html",
    },
    {
        "slug": "spain-almeria-andalucia-modernizacion-invernaderos-grants.html",
        "lang": "en",
        "country": "ES",
        "cluster_id": None,
        "flag": "🇪🇸",
        "short_label": "Spain (MAPA · Andalucía Almería · Murcia Water/Solar)",
        "title": "Spain Greenhouse Modernization Grants: Almería, Andalucía & MAPA | Inwoovation",
        "h1": "Spain Protected Horticulture & Solar Greenhouse Modernization Grants (Andalucía Almería, Murcia & MAPA FEADER)",
        "meta_desc": "8 verified Spanish greenhouse modernization, desalination drip recirculation & agrivoltaic grants across Andalucía (Almería), Región de Murcia & national MAPA programs.",
        "focus_keywords": "subvenciones modernización invernaderos Almería Junta de Andalucía, ayudas eficiencia energética invernaderos MAPA, riego tecnificado Murcia",
        "default_capex": 360000,
        "default_grant_pct": 45,
        "default_savings": 74000,
        "currency_code": "EUR",
        "climate_link": "/climate/almeria-spain-parral-greenhouse-climate-guide.html",
        "tool_link": "/tools/evapotranspiration-penman-monteith-calculator.html",
        "article_link": "/articles/article-73-closed-loop-nutrient-recirculation-davies-ion-balance.html",
    },
    {
        "slug": "italy-pnrr-parco-agrisolare-isismea-serre-grants.html",
        "lang": "en",
        "country": "IT",
        "cluster_id": "IT-LOM-PO-VALLEY",
        "flag": "🇮🇹",
        "short_label": "Italy (MASAF Parco Agrisolare · ISMEA · CSR)",
        "title": "Italy Greenhouse & Agrisolar Subsidies: Parco Agrisolare & ISMEA | Inwoovation",
        "h1": "Italy Protected Horticulture, Serre & Photovoltaic Subsidies (MASAF Parco Agrisolare up to 80%, ISMEA & Regional CSR)",
        "meta_desc": "5 verified Italian serre & CEA capital incentives: MASAF PNRR Parco Agrisolare (up to 80% rooftop PV + storage), PNRR Precision Ag mechanization, ISMEA & Regional CSR.",
        "focus_keywords": "bando Parco Agrisolare serre agricole, contributi a fondo perduto serre idroponiche ISMEA, CSR Lombardia Veneto Emilia-Romagna orticoltura protetta",
        "default_capex": 490000,
        "default_grant_pct": 65,
        "default_savings": 102000,
        "currency_code": "EUR",
        "climate_link": "/climate/almeria-spain-parral-greenhouse-climate-guide.html",
        "tool_link": "/tools/regional-climate-subsidy-capex-payback-simulator.html",
        "article_link": "/articles/article-72-semi-closed-greenhouse-mollier-psychrometrics-latent-heat.html",
    },
    {
        "slug": "denmark-groen-omstilling-vaeksthus-heat-pump-grants.html",
        "lang": "en",
        "country": "DK",
        "cluster_id": None,
        "flag": "🇩🇰",
        "short_label": "Denmark (Landbrugsstyrelsen · Energistyrelsen)",
        "title": "Denmark Commercial Greenhouse Grants: Væksthus Heat Pump & LED | Inwoovation",
        "h1": "Denmark Commercial Glasshouse (Væksthus) Decarbonization & Environmental Technology Grants",
        "meta_desc": "Verified Danish protected-horticulture subsidies for Odense/Funen & Jutland: Landbrugsstyrelsen Miljø- og klimateknologi and Energistyrelsen Erhvervspuljen heat pumps.",
        "focus_keywords": "tilskud væksthus varmepumpe Danmark, Erhvervspuljen gartneri Energistyrelsen, miljøteknologi gartneri Landbrugsstyrelsen",
        "default_capex": 4200000,
        "default_grant_pct": 40,
        "default_savings": 860000,
        "currency_code": "DKK",
        "climate_link": "/climate/westland-netherlands-greenhouse-climate-guide.html",
        "tool_link": "/tools/greenhouse-energy-tariff-bess-p2h-arbitrage-calculator.html",
        "article_link": "/articles/article-26-greenhouse-heating-load-din-v-18599.html",
    },
    {
        "slug": "sweden-jordbruksverket-klimatklivet-vaxthus-grants.html",
        "lang": "en",
        "country": "SE",
        "cluster_id": None,
        "flag": "🇸🇪",
        "short_label": "Sweden (Jordbruksverket · Naturvårdsverket Klimatklivet)",
        "title": "Sweden Commercial Greenhouse Subsidies: Klimatklivet & Jordbruksverket | Inwoovation",
        "h1": "Sweden Commercial Greenhouse (Växthus) Energy Transition Grants: Klimatklivet & Jordbruksverket",
        "meta_desc": "Verified Swedish commercial greenhouse grants in SEK: Naturvårdsverket Klimatklivet fossil-free heating conversion (up to 50–70%) and Jordbruksverket horticulture investment.",
        "focus_keywords": "Klimatklivet växthus bidrag, Jordbruksverket investeringsstöd trädgård energi, växthus värmepump LED stöd Sverige",
        "default_capex": 6400000,
        "default_grant_pct": 50,
        "default_savings": 1320000,
        "currency_code": "SEK",
        "climate_link": "/climate/westland-netherlands-greenhouse-climate-guide.html",
        "tool_link": "/tools/greenhouse-heating-load-thermal-screen-calculator.html",
        "article_link": "/articles/article-02-dli-vertical-farming.html",
    },
    {
        "slug": "finland-ruokavirasto-kasvihuone-led-energy-grants.html",
        "lang": "en",
        "country": "FI",
        "cluster_id": None,
        "flag": "🇫🇮",
        "short_label": "Finland (Ruokavirasto · Business Finland Energy Aid)",
        "title": "Finland Commercial Greenhouse Grants: Ruokavirasto & Energy Aid | Inwoovation",
        "h1": "Finland Year-Round Commercial Greenhouse (Kasvihuone) Energy, LED & Thermal Storage Subsidies",
        "meta_desc": "Verified Finnish glasshouse capital grants for Ostrobothnia (Närpes) & southern Finland: Ruokavirasto agricultural investment grants (up to 40%) & Energy Aid.",
        "focus_keywords": "kasvihuone investointituki Ruokavirasto, energiatuki puutarhatalous Suomi, Närpes greenhouse LED heat pump grant",
        "default_capex": 650000,
        "default_grant_pct": 40,
        "default_savings": 142000,
        "currency_code": "EUR",
        "climate_link": "/climate/westland-netherlands-greenhouse-climate-guide.html",
        "tool_link": "/tools/dli-spectrum-photomorphogenesis-calculator.html",
        "article_link": "/articles/article-02-dli-vertical-farming.html",
    },
    {
        "slug": "canada-ontario-bc-greenhouse-energy-led-grants.html",
        "lang": "en",
        "country": "CA",
        "cluster_id": "CA-ON-LEAMINGTON",
        "flag": "🇨🇦",
        "short_label": "Canada (AAFC Clean Tech + Ontario Leamington + BC + QC)",
        "title": "Canada Commercial Greenhouse Grants: AAFC, Save on Energy ON & BC | Inwoovation",
        "h1": "Canada Commercial Greenhouse Subsidies (AAFC Agricultural Clean Tech, Ontario Save on Energy & BC CleanBC)",
        "meta_desc": "10 verified Canadian greenhouse grants across Leamington/Kingsville (ON), Fraser Valley (BC) & Quebec: AAFC Clean Tech, IESO Save on Energy LED/curtains, Enbridge & Hydro-Québec.",
        "focus_keywords": "Leamington Ontario greenhouse grants, Save on Energy horticultural LED rebate, AAFC Agricultural Clean Technology Program greenhouse, BC Fraser Valley greenhouse rebates",
        "default_capex": 720000,
        "default_grant_pct": 45,
        "default_savings": 154000,
        "currency_code": "CAD",
        "climate_link": "/climate/leamington-ontario-canada-greenhouse-guide.html",
        "tool_link": "/tools/regional-climate-subsidy-capex-payback-simulator.html",
        "article_link": "/articles/article-26-greenhouse-heating-load-din-v-18599.html",
    },
    {
        "slug": "australia-victoria-cea-greenhouse-energy-water-grants.html",
        "lang": "en",
        "country": "AU",
        "cluster_id": "AU-VIC-SHEPPARTON",
        "flag": "🇦🇺",
        "short_label": "Australia (CEFC · ARENA · Victoria VEU · NSW/SA)",
        "title": "Australia Protected Cropping & Greenhouse Grants: CEFC, VEU & Water | Inwoovation",
        "h1": "Australia Commercial Protected Cropping & Glasshouse Incentives (CEFC Ag Loans, Victorian VEU & Horticultural Netting/Water)",
        "meta_desc": "4 verified Australian protected-cropping incentives across Victoria, South Australia (Virginia/Adelaide Plains), NSW & Queensland: CEFC green finance, VEU & state rebates.",
        "focus_keywords": "protected cropping grants Australia, Victorian Energy Upgrades greenhouse heat pump, Adelaide Plains glasshouse subsidy, CEFC agricultural energy loan",
        "default_capex": 680000,
        "default_grant_pct": 35,
        "default_savings": 128000,
        "currency_code": "AUD",
        "climate_link": "/climate/virginia-adelaide-plains-australia-guide.html",
        "tool_link": "/tools/regional-climate-subsidy-capex-payback-simulator.html",
        "article_link": "/articles/article-72-semi-closed-greenhouse-mollier-psychrometrics-latent-heat.html",
    },
    {
        "slug": "new-zealand-eeca-gidif-greenhouse-boiler-conversion-grants.html",
        "lang": "en",
        "country": "NZ",
        "cluster_id": None,
        "flag": "🇳🇿",
        "short_label": "New Zealand (EECA Process Heat · MPI SFFF)",
        "title": "New Zealand Commercial Glasshouse Grants: EECA Boiler Conversion & MPI | Inwoovation",
        "h1": "New Zealand Commercial Glasshouse Decarbonization & Horticulture Grants (EECA Process Heat & MPI SFFF)",
        "meta_desc": "Verified New Zealand protected-cropping subsidies in NZD for Pukekohe (Auckland) & Canterbury: EECA coal/gas boiler conversion to biomass or electric heat pumps & MPI grants.",
        "focus_keywords": "EECA greenhouse heat pump grant New Zealand, Pukekohe glasshouse decarbonisation funding, MPI Sustainable Food and Fibre Futures horticulture",
        "default_capex": 740000,
        "default_grant_pct": 40,
        "default_savings": 146000,
        "currency_code": "NZD",
        "climate_link": "/climate/pukekohe-auckland-new-zealand-greenhouse-guide.html",
        "tool_link": "/tools/regional-climate-subsidy-capex-payback-simulator.html",
        "article_link": "/articles/article-26-greenhouse-heating-load-din-v-18599.html",
    },
    {
        "slug": "japan-maff-smart-greenhouse-heat-pump-subsidies.html",
        "lang": "en",
        "country": "JP",
        "cluster_id": "JP-08-TSUKUBA",
        "flag": "🇯🇵",
        "short_label": "Japan (MAFF Power-Up · Heat Pump · 8 Prefectures)",
        "title": "Japan Smart Greenhouse & Heat-Pump Subsidies (MAFF up to 50%) | Inwoovation",
        "h1": "Japan Commercial Greenhouse, Hybrid Heat-Pump & Smart Horticulture Subsidies (MAFF & Prefectural Cost-Share)",
        "meta_desc": "16 verified Japanese facility-horticulture grants from MAFF & prefectures (Ibaraki, Aichi, Kochi, Kumamoto, Shizuoka, Hokkaido): up to 50% CAPEX for heat pumps & environmental ICT.",
        "focus_keywords": "Japan MAFF smart greenhouse subsidy, Japanese facility horticulture heat pump grant, Tsukuba Kochi Aichi greenhouse cost share",
        "default_capex": 65000000,
        "default_grant_pct": 50,
        "default_savings": 13500000,
        "currency_code": "JPY",
        "climate_link": "/climate/aichi-toyohashi-japan-protected-agriculture-guide.html",
        "tool_link": "/tools/regional-climate-subsidy-capex-payback-simulator.html",
        "article_link": "/articles/article-72-semi-closed-greenhouse-mollier-psychrometrics-latent-heat.html",
        "alt_lang": ("ja", "shisetsu-engei-hojyokin-heatpump-shoene-maff-ja.html"),
    },
    {
        "slug": "shisetsu-engei-hojyokin-heatpump-shoene-maff-ja.html",
        "lang": "ja",
        "country": "JP",
        "cluster_id": "JP-08-TSUKUBA",
        "flag": "🇯🇵",
        "short_label": "日本 (日本語: 農水省 産地パワーアップ・ヒートポンプ補助金)",
        "title": "施設園芸・スマート温室の補助金総覧：ヒートポンプ・省エネ設備（農林水産省・都道府県） | Inwoovation",
        "h1": "日本の施設園芸・スマート温室・農業用ヒートポンプ補助金ガイド（農林水産省 産地生産基盤パワーアップ事業・都道府県別支援）",
        "meta_desc": "農林水産省および主要園芸県（愛知・茨城・高知・熊本・静岡・北海道など）の検証済み16制度を網羅。ヒートポンプ・多層保温カーテン・統合環境制御の補助率（最大1/2）と投資回収年数を試算。",
        "focus_keywords": "施設園芸 補助金 ヒートポンプ, 産地生産基盤パワーアップ事業 温室, スマート農業 環境制御 補助金 農林水産省, 施設園芸 省エネ 多層カーテン 助成金",
        "default_capex": 65000000,
        "default_grant_pct": 50,
        "default_savings": 13500000,
        "currency_code": "JPY",
        "climate_link": "/climate/aichi-toyohashi-japan-protected-agriculture-guide.html",
        "tool_link": "/tools/regional-climate-subsidy-capex-payback-simulator.html",
        "article_link": "/articles/ja/article-81-venlo-heat-pump-latent-dehumidification-enthalpy-recovery-subsidy-payback-jp.html",
        "alt_lang": ("en", "japan-maff-smart-greenhouse-heat-pump-subsidies.html"),
    },
    {
        "slug": "south-korea-mafra-smartfarm-greenhouse-grants.html",
        "lang": "en",
        "country": "KR",
        "cluster_id": "KR-GN-MIRYANG",
        "flag": "🇰🇷",
        "short_label": "South Korea (MAFRA Smart Farm · Geothermal/Heat-Pump)",
        "title": "South Korea Smart Farm & Greenhouse Energy Grants (MAFRA 50–80%) | Inwoovation",
        "h1": "South Korea Commercial Smart-Farm, Geothermal Heat-Pump & Horticultural Modernization Grants (MAFRA & Innovation Valleys)",
        "meta_desc": "Verified South Korean protected-horticulture grants from MAFRA & 4 Smart Farm Innovation Valleys (Gimje, Sangju, Miryang, Goheung): up to 50–80% heat-pump & ICT cost share.",
        "focus_keywords": "South Korea MAFRA smart farm grant, Korean greenhouse geothermal heat pump subsidy, Smart Farm Innovation Valley Miryang Gimje Sangju Goheung",
        "default_capex": 600000000,
        "default_grant_pct": 50,
        "default_savings": 125000000,
        "currency_code": "KRW",
        "climate_link": "/climate/gimje-smart-farm-innovation-valley-korea-guide.html",
        "tool_link": "/tools/regional-climate-subsidy-capex-payback-simulator.html",
        "article_link": "/articles/article-73-closed-loop-nutrient-recirculation-davies-ion-balance.html",
        "alt_lang": ("ko", "korea-smartfarm-greenhouse-heat-pump-subsidies-ko.html"),
    },
    {
        "slug": "korea-smartfarm-greenhouse-heat-pump-subsidies-ko.html",
        "lang": "ko",
        "country": "KR",
        "cluster_id": "KR-GN-MIRYANG",
        "flag": "🇰🇷",
        "short_label": "대한민국 (한국어: 농식품부 스마트팜·에너지절감시설 보조금)",
        "title": "스마트팜·시설원예 보조금 총람: 농업용 히트펌프·에너지절감·ICT 융복합 지원사업 | Inwoovation",
        "h1": "대한민국 시설원예·스마트팜 보조금 및 에너지절감 히트펌프 지원사업 완벽 가이드 (농림축산식품부·4대 혁신밸리·시군 농업기술센터)",
        "meta_desc": "농림축산식품부 스마트팜 ICT 융복합, 농업에너지이용효율화(지열·공기열 히트펌프·다겹보온커튼 최대 50~80%), 원예시설현대화 및 김제·상주·밀양·고흥 혁신밸리 보조사업 총정리 및 투자회수 계산기.",
        "focus_keywords": "스마트팜 보조금, 농업에너지이용효율화사업 히트펌프, 원예시설현대화 지원사업, 청년창업농 스마트팜 혁신밸리 김제 상주 밀양 고흥",
        "default_capex": 600000000,
        "default_grant_pct": 50,
        "default_savings": 125000000,
        "currency_code": "KRW",
        "climate_link": "/climate/gimje-smart-farm-innovation-valley-korea-guide.html",
        "tool_link": "/tools/regional-climate-subsidy-capex-payback-simulator.html",
        "article_link": "/articles/article-73-closed-loop-nutrient-recirculation-davies-ion-balance.html",
        "alt_lang": ("en", "south-korea-mafra-smartfarm-greenhouse-grants.html"),
    },
    {
        "slug": "uae-abu-dhabi-adio-agtech-desert-cea-incentives.html",
        "lang": "en",
        "country": "AE",
        "cluster_id": None,
        "flag": "🇦🇪",
        "short_label": "United Arab Emirates (ADIO AgTech · Emirates Dev Bank)",
        "title": "UAE AgTech & Desert CEA Greenhouse Incentives: ADIO & EDB Financing | Inwoovation",
        "h1": "United Arab Emirates Desert CEA, Semi-Closed Glasshouse & Vertical Farm Incentives (ADIO AgTech & Emirates Development Bank)",
        "meta_desc": "Verified UAE controlled-environment agriculture incentives across Abu Dhabi & Dubai: ADIO AgTech R&D/CAPEX rebates, Emirates Development Bank AgriTech financing & MOCCAE.",
        "focus_keywords": "ADIO AgTech incentive Abu Dhabi, UAE vertical farm semi-closed greenhouse grant, Emirates Development Bank food security financing",
        "default_capex": 3200000,
        "default_grant_pct": 35,
        "default_savings": 640000,
        "currency_code": "AED",
        "climate_link": "/climate/al-ain-abu-dhabi-uae-desert-greenhouse-guide.html",
        "tool_link": "/tools/psychrometric-mollier-greenhouse-dehumidifier.html",
        "article_link": "/articles/article-72-semi-closed-greenhouse-mollier-psychrometrics-latent-heat.html",
    },
    {
        "slug": "singapore-sfa-agri-cluster-transformation-act-fund.html",
        "lang": "en",
        "country": "SG",
        "cluster_id": None,
        "flag": "🇸🇬",
        "short_label": "Singapore (SFA ACT Fund up to 70% · EnterpriseSG)",
        "title": "Singapore CEA & Vertical Farm Grants: SFA Agri-Cluster Transformation | Inwoovation",
        "h1": "Singapore Controlled-Environment Agriculture & Vertical Farm Subsidies (SFA Agri-Cluster Transformation ACT Fund up to 70%)",
        "meta_desc": "Verified Singapore Food Agency (SFA) Agri-Cluster Transformation (ACT) Fund co-funding up to 70% for high-efficacy LEDs, HVAC dehumidification & automated CEA farms.",
        "focus_keywords": "Singapore Food Agency ACT Fund grant, Singapore vertical farming subsidy 70%, Enterprise Singapore Energy Efficiency Grant agriculture",
        "default_capex": 1200000,
        "default_grant_pct": 70,
        "default_savings": 240000,
        "currency_code": "SGD",
        "climate_link": "/climate/cameron-highlands-malaysia-tropical-highland-guide.html",
        "tool_link": "/tools/dli-spectrum-photomorphogenesis-calculator.html",
        "article_link": "/articles/article-02-dli-vertical-farming.html",
    },
    # --- 12 HIGH-CPC FLAGSHIP STATUTORY PROGRAM & REGIONAL WALKTHROUGH GUIDES ---
    {
        "slug": "usda-reap-greenhouse-solar-heat-pump-50-percent-grant-guide.html",
        "lang": "en",
        "country": "US",
        "region_prefix": ("US-FED",),
        "priority_ids": [
            "US-FED-USDA-REAP",
            "US-FED-USDA-NRCS-EQIP-HIGH-TUNNEL-CEA",
            "US-FED-USDA-VAPG-PRODUCER",
            "US-PA-SCC-REAP-TAX-CREDIT",
        ],
        "cluster_id": "US-NY-UPSTATE",
        "flag": "🇺🇸",
        "short_label": "USDA REAP 50% Greenhouse Solar & Heat-Pump Walkthrough",
        "hub_label": "USDA REAP 50% Grant Walkthrough (Solar PV, Heat Pumps & Thermal Screens)",
        "title": "USDA REAP Greenhouse Solar & Heat-Pump 50% Grant Guide | Inwoovation",
        "h1": "USDA REAP 50% Commercial Greenhouse Solar PV, Heat-Pump & Energy Efficiency Grant Walkthrough",
        "meta_desc": "Step-by-step USDA REAP grant walkthrough for commercial greenhouses: 50% renewable energy & EEI caps (USD 1M / USD 500k), SAM.gov UEI filing, audits & ROI.",
        "focus_keywords": "USDA REAP greenhouse grant 50 percent, USDA REAP heat pump solar greenhouse, Rural Energy for America Program CEA eligibility, REAP energy audit scoring",
        "default_capex": 600000,
        "default_grant_pct": 50,
        "default_savings": 128000,
        "sim_capex_m2": 95,
        "sim_area_ha": 2.0,
        "currency_code": "USD",
        "nav_country": "US",
        "nav_query": "REAP",
        "nav_category": "renewables",
        "climate_link": "/climate/salinas-valley-california-salad-bowl-guide.html",
        "tool_link": "/tools/regional-climate-subsidy-capex-payback-simulator.html?cluster=US-NY-UPSTATE&grantPct=50&capex=95&area=2.0",
        "article_link": "/articles/article-62-us-50-state-agricultural-grant-playbook.html",
        "walkthrough_title": "🏛️ USDA REAP (7 CFR Part 4280) Statutory Walkthrough for Commercial Glasshouses",
        "walkthrough_sections": [
            (
                "Grant Ceiling Structure & IRA 50% Cost-Share Eligibility",
                "Under the Rural Energy for America Program (REAP), agricultural producers deriving at least 50% of gross income from agricultural operations qualify nationwide (including urban and peri-urban farms), while rural small businesses qualify in non-metropolitan census tracts. Renewable Energy Systems (RES—rooftop/ground-mount solar PV, geothermal heat pumps, biomass boilers) qualify for up to USD 1,000,000 in direct grant funding, while Energy Efficiency Improvements (EEI—double aluminum thermal curtains, DLC horticultural LED retrofits, condensing hydronic buffers, VFD circulation pumps) qualify for up to USD 500,000.",
            ),
            (
                "Technical Report, Energy Audit & Competitive Scoring Architecture",
                "Projects exceeding USD 200,000 in total eligible CAPEX require an independent ASHRAE Level II / ANSI-ASABE S612 agricultural energy audit or formal energy assessment proving quantified kWh, therm, or propane reduction. Applications score highest when simple payback falls below 10 years, environmental GHG reductions exceed 25% of baseline heating fuel, and matching private equity or utility rebates (such as NYSERDA, Mass Save, or CDFA) are fully documented via signed bank commitment letters prior to the quarterly state Rural Development intake cutoff.",
            ),
            (
                "Stacking Federal Section 48E ITC & State Utility Rebates Without Double-Dipping",
                "Commercial greenhouse operators routinely pair a 25%–50% USDA REAP direct grant with the federal Investment Tax Credit (Section 48 / 48E at 30% base rate plus domestic-content or energy-community adders), MACRS 5-year accelerated depreciation, and state utility custom kWh incentives. Remember that cumulative federal grants cannot exceed 75% of total eligible project cost, and zero binding equipment deposits or site clearing may occur before USDA Rural Development completes NEPA environmental clearance.",
            ),
        ],
    },
    {
        "slug": "california-cdfa-sweep-greenhouse-fertigation-pump-grant-guide.html",
        "lang": "en",
        "country": "US",
        "region_prefix": ("US-CA", "US-FED"),
        "priority_ids": [
            "US-CA-CDFA-SWEEP",
            "US-CA-CDFA-HSP",
            "US-CA-CEC-FPIP",
            "US-FED-USDA-REAP",
        ],
        "cluster_id": "US-CA-SALINAS",
        "flag": "🌴",
        "short_label": "California CDFA SWEEP Fertigation & Pump Grant Walkthrough",
        "hub_label": "California CDFA SWEEP Walkthrough (Drip Telemetry, VFDs & Solar Pumps)",
        "title": "California CDFA SWEEP Greenhouse Fertigation & Pump Grant | Inwoovation",
        "h1": "California CDFA SWEEP Greenhouse Fertigation, VFD Pump & Solar Irrigation Grant Walkthrough",
        "meta_desc": "Walkthrough of California CDFA SWEEP grants (up to USD 200,000) for commercial greenhouses & nurseries: soil moisture telemetry, VFDs, SGMA bonus & REAP stacking.",
        "focus_keywords": "CDFA SWEEP greenhouse grant guide, California fertigation pump VFD subsidy, Salinas Oxnard greenhouse water efficiency grant, SWEEP GHG calculator",
        "default_capex": 350000,
        "default_grant_pct": 60,
        "default_savings": 84000,
        "sim_capex_m2": 75,
        "sim_area_ha": 2.0,
        "currency_code": "USD",
        "nav_country": "US-CA",
        "nav_query": "SWEEP",
        "nav_category": "water",
        "climate_link": "/climate/salinas-valley-california-salad-bowl-guide.html",
        "tool_link": "/tools/regional-climate-subsidy-capex-payback-simulator.html?cluster=US-CA-SALINAS&grantPct=60&capex=75&area=2.0",
        "article_link": "/articles/article-66-california-sweep-vs-texas-twdb-agricultural-water-grants.html",
        "walkthrough_title": "💧 CDFA SWEEP Statutory Walkthrough: Dual Water + GHG Quantification & SGMA Scoring",
        "walkthrough_sections": [
            (
                "Dual Eligibility Mandate: Simultaneous Water Savings & GHG Reduction",
                "Administered by the California Department of Food and Agriculture (CDFA) Office of Environmental Farming and Innovation, the State Water Efficiency and Enhancement Program (SWEEP) awards up to USD 200,000 per agricultural operation with zero mandatory cash match (though optional cost-share boosts scoring). Commercial greenhouses and container nurseries qualify by pairing precision drip/ebb-and-flow recirculation, substrate TDR moisture sensors, and evapotranspiration-linked fertigation controllers with pump-energy retrofits such as Variable Frequency Drives (VFDs), low-pressure boosters, or dedicated agricultural solar PV arrays.",
            ),
            (
                "Pump Efficiency Tests, CARB GHG Calculator & SGMA Overdraft Priority",
                "Every SWEEP filing must submit 12 months of baseline PG&E, SCE, or SDG&E electric pump bills (or diesel fuel logs), an accredited pump-efficiency test report (dated within 24 months for pumps over 25 hp), and verified output from the official CARB Greenhouse Gas Quantification Methodology calculator. Operations situated inside DWR Bulletin 118 Critically Overdrafted Groundwater Basins—including Monterey County (Salinas Valley), Fresno, Tulare, Kern, and Ventura coastal aquifers—plus SB 535 Disadvantaged Communities earn substantial statutory scoring advantages.",
            ),
            (
                "Multi-Layer California Stacking Protocol (CDFA SWEEP + IOU Rebates + USDA REAP)",
                "California CEA growers can legally stack CDFA SWEEP water/pump awards with utility custom energy rebates (PG&E/SCE/SDG&E horticultural LED and dehumidification incentives) and federal USDA REAP grants on distinct project line items, driving combined non-dilutive coverage to 60%–85% of total retrofit CAPEX while strictly avoiding duplicate reimbursement on identical equipment serial numbers or invoices.",
            ),
        ],
    },
    {
        "slug": "nyserda-cea-greenhouse-led-dehumidification-rebate-guide.html",
        "lang": "en",
        "country": "US",
        "region_prefix": ("US-NY", "US-MA", "US-FED"),
        "priority_ids": [
            "US-NY-NYSERDA-CEA-AGTECH",
            "US-NY-NYSERDA-AEEP",
            "US-NY-AGM-CRF",
            "US-MA-MDAR-ENER",
            "US-FED-USDA-REAP",
        ],
        "cluster_id": "US-NY-UPSTATE",
        "flag": "🗽",
        "short_label": "NYSERDA CEA LED & Dehumidification Rebate Walkthrough",
        "hub_label": "NYSERDA & Northeast CEA Walkthrough (DLC LEDs, Heat Pumps & Dehumidification)",
        "title": "NYSERDA CEA Greenhouse LED & Dehumidification Rebate Guide | Inwoovation",
        "h1": "NYSERDA & Northeast CEA Commercial Greenhouse LED, Heat-Pump & Dehumidification Rebate Walkthrough",
        "meta_desc": "Technical walkthrough of NYSERDA Agriculture & CEA incentives, NY/MA utility DLC LED rebates, heat-pump dehumidification M&V, and USDA REAP stacking.",
        "focus_keywords": "NYSERDA CEA greenhouse rebate, New York horticultural LED lighting incentive, Northeast greenhouse dehumidification heat pump grant, ConEd National Grid CEA",
        "default_capex": 540000,
        "default_grant_pct": 50,
        "default_savings": 118000,
        "sim_capex_m2": 95,
        "sim_area_ha": 2.0,
        "currency_code": "USD",
        "nav_country": "US-NY",
        "nav_query": "NYSERDA",
        "nav_category": "energy",
        "climate_link": "/climate/leamington-ontario-canada-greenhouse-guide.html",
        "tool_link": "/tools/regional-climate-subsidy-capex-payback-simulator.html?cluster=US-NY-UPSTATE&grantPct=50&capex=95&area=2.0",
        "article_link": "/articles/article-65-pnw-northeast-cea-greenhouse-energy-grants.html",
        "walkthrough_title": "💡 NYSERDA & Northeast Utility CEA Incentive Walkthrough (DLC PPE, HVAC & M&V)",
        "walkthrough_sections": [
            (
                "Why Upstate New York & New England Deliver Top-Decile CEA Rebate Economics",
                "Upstate New York and Massachusetts combine harsh winter heating degree-hours (exceeding 100,000 K·h/yr at 19.5 °C setpoint) with steep December DLI troughs (~5–7 mol/m²/day) and elevated retail commercial kWh tariffs. NYSERDA Agriculture Energy Audit Program (AEAP), NYSERDA Clean Energy Fund CEA tracks, National Grid, NYSEG/RG&E, Con Edison, and Mass Save directly subsidize high-efficacy DLC-listed horticultural LED fixtures (≥ 2.8–3.6 µmol/J replacing 1,000 W double-ended HPS), double thermal curtains, and integrated heat-pump dehumidifiers.",
            ),
            (
                "Pre-Installation Technical Review & Metered kWh Savings Verification",
                "Before issuing fixture or HVAC purchase orders, growers should schedule a no-cost NYSERDA FlexTech or Agriculture Energy Audit to establish baseline connected kW, photoperiod duty cycles, and winter boiler gas burn. Prescriptive LED rebates pay fixed USD per fixture or USD per kW reduced, whereas Custom CEA HVAC and dehumidification incentives pay based on verified first-year kWh and therm savings modeled across 8,760 hourly weather bins.",
            ),
            (
                "Co-Funding NYSERDA Utility Incentives with NY AGM CRF & Federal USDA REAP",
                "Combining utility custom incentives (covering 30%–50% of incremental LED/HVAC retrofit cost) with New York Department of Agriculture & Markets Climate Resilient Farming (CRF) grants and USDA REAP 50% grants compresses full-facility LED + dehumidification payback from 5.8 years down to 1.9–2.7 years while reducing winter summer peak demand charges.",
            ),
        ],
    },
    {
        "slug": "ble-bundesprogramm-energieeffizienz-gewaechshaus-40-prozent-leitfaden.html",
        "lang": "de",
        "country": "DE",
        "priority_ids": [
            "DE-BLE-ENERGIE",
            "DE-BAFA-EEW-MODUL4",
            "DE-BLE-TORFMINDERUNG",
            "DE-BY-BAYSL-GARTENBAU",
        ],
        "cluster_id": "DE-BY-KNOBLAUCHSLAND",
        "flag": "🇩🇪",
        "short_label": "BLE Bundesprogramm Energieeffizienz (bis 40–55 % Zuschuss)",
        "hub_label": "Germany BLE Energy Efficiency 40% Walkthrough (Deutsch — DIN V 18599 & Heat Pumps)",
        "title": "BLE Bundesprogramm Energieeffizienz Gewächshaus 40% Leitfaden | Inwoovation",
        "h1": "BLE Bundesprogramm Energieeffizienz im Gartenbau: 40-%-Leitfaden für Gewächshaus-Wärmepumpen, Energieschirme & DIN V 18599",
        "meta_desc": "Praxisleitfaden zum BLE-Bundesprogramm Energieeffizienz im Unterglasgartenbau: bis 40–55 % Zuschuss für Wärmepumpen, Energieschirme, LED & CO2-Einsparkonzept.",
        "focus_keywords": "BLE Bundesprogramm Energieeffizienz Gewächshaus, 40 Prozent Zuschuss Wärmepumpe Gartenbau, CO2-Einsparkonzept DIN V 18599 BLE, Verbot vorzeitiger Maßnahmenbeginn",
        "default_capex": 650000,
        "default_grant_pct": 40,
        "default_savings": 138000,
        "sim_capex_m2": 90,
        "sim_area_ha": 2.0,
        "currency_code": "EUR",
        "nav_country": "DE",
        "nav_query": "BLE",
        "nav_category": "energy",
        "climate_link": "/climate/nuernberg-knoblauchsland-bavaria-greenhouse-climate-guide.html",
        "tool_link": "/tools/regional-climate-subsidy-capex-payback-simulator.html?cluster=DE-BY-KNOBLAUCHSLAND&grantPct=40&capex=90&area=2.0",
        "article_link": "/articles/de/article-78-eu-gewaechshaus-energieaudit-din-18599-ble-foerderung-hofnachfolge.html",
        "walkthrough_title": "🏛️ BLE-Förderleitfaden (BMLEH): Einzelmaßnahmen, Systemische Konzepte & CO₂-Effizienz",
        "walkthrough_sections": [
            (
                "Fördermodule im BLE-Bundesprogramm: 30 % Einzelmaßnahmen vs. 40 %–55 % Systemkonzepte",
                "Das Bundesprogramm zur Steigerung der Energieeffizienz und CO₂-Einsparung in Landwirtschaft und Gartenbau (bewilligt durch die Bundesanstalt für Landwirtschaft und Ernährung, BLE) trennt klar zwischen Einzelmaßnahmen (z. B. moderne Mehrfach-Energieschirme, hocheffiziente LED-Assimilationsbelichtung, drehzahlgeregelte Umwälzpumpen mit typischerweise bis zu 30 % Zuschuss) und ganzheitlichen Systemkonzepten inklusive Großwärmepumpen, geschichteten Pufferspeichern (Ri > 10), Abwärmenutzung und regenerativer Wärmenetze mit bis zu 40 % bzw. bis zu 55 % Fördersatz bei Erfüllung der KMU- und Effizienzschwellen.",
            ),
            (
                "Zertifizierte Energieberatung & CO₂-Einsparkonzept (Teil A & B)",
                "Voraussetzung für systemische Fördermodule ist ein durch einen bei der BLE gelisteten Agrar-Energieberater erstelltes Energieeinsparkonzept auf Basis realer 3-Jahres-Verbrauchsdaten (Erdgas, Heizöl, Strom) und nachvollziehbarer Bilanzierung (DIN V 18599 / KTBL-Verfahren). Maßgeblich für die Bewilligung sind die geforderte Mindest-CO₂-Minderung sowie das Verhältnis aus beantragter Fördersumme je eingesparter Tonne CO₂-Äquivalent über die Nutzungsdauer.",
            ),
            (
                "Striktes Verbot des vorzeitigen Maßnahmenbeginns & Kombination mit Rentenbank-Zinsverbilligung",
                "Im deutschen Zuwendungsrecht (§ 44 BHO) gilt ausnahmslos: Weder schriftliche Auftragsbestätigungen noch Anzahlungen dürfen vor Zugang des formellen BLE-Zuwendungsbescheids erfolgen. Für die verbleibenden 60 % Restinvestition sowie die Zwischenfinanzierung bis zur Verwendungsnachweisprüfung empfiehlt sich die Kombination mit dem Programm Landwirtschaftliche Rentenbank Nachhaltigkeit über die Hausbank.",
            ),
        ],
    },
    {
        "slug": "bayern-baysl-gartenbau-gewaechshaus-investitionsfoerderung-leitfaden.html",
        "lang": "de",
        "country": "DE",
        "region_prefix": ("DE-BY", "DE-FED"),
        "priority_ids": [
            "DE-BY-BAYSL-GARTENBAU",
            "DE-BLE-ENERGIE",
            "DE-BAFA-EEW-MODUL4",
        ],
        "cluster_id": "DE-BY-KNOBLAUCHSLAND",
        "flag": "🥨",
        "short_label": "Bayern BaySL & AELF Gartenbau-Investitionsförderung",
        "hub_label": "Bavaria BaySL Horticulture Investment Walkthrough (Deutsch — Knoblauchsland & AELF)",
        "title": "Bayern BaySL Gartenbau & Gewächshaus Förderung Leitfaden | Inwoovation",
        "h1": "Bayern BaySL Gartenbau- & Gewächshaus-Investitionsförderung: Leitfaden für Betriebe im Knoblauchsland & Oberbayern",
        "meta_desc": "Leitfaden zur bayerischen Gartenbau-Förderung (BaySL, StMELF, AELF): Zuschüsse für geschlossene Bewässerung, Gewächshaustechnik, Junglandwirte & BLE-Abgrenzung.",
        "focus_keywords": "Bayern BaySL Gartenbau Förderung, StMELF Gewächshaus Zuschuss Bayern, Knoblauchsland Agrarinvestitionsförderung AELF, Junglandwirte Zuschuss Bayern",
        "default_capex": 580000,
        "default_grant_pct": 35,
        "default_savings": 122000,
        "sim_capex_m2": 85,
        "sim_area_ha": 1.5,
        "currency_code": "EUR",
        "nav_country": "DE",
        "nav_query": "Bayern",
        "nav_category": "energy",
        "climate_link": "/climate/nuernberg-knoblauchsland-bavaria-greenhouse-climate-guide.html",
        "tool_link": "/tools/regional-climate-subsidy-capex-payback-simulator.html?cluster=DE-BY-KNOBLAUCHSLAND&grantPct=35&capex=85&area=1.5",
        "article_link": "/articles/de/article-81-waermepumpen-entfeuchtung-latente-enthalpierueckgewinnung-foerdermittel-amortisation.html",
        "walkthrough_title": "🥨 Bayerisches Sonderprogramm Landwirtschaft (BaySL) & StMELF-Antragsleitfaden",
        "walkthrough_sections": [
            (
                "Förderschwerpunkte im BaySL für den bayerischen Unterglas- und Freilandgartenbau",
                "Das Bayerische Sonderprogramm Landwirtschaft (BaySL) des StMELF ergänzt das Bundesprogramm gezielt dort, wo Betriebe in moderne Gewächshaus-Klimatechnik, geschlossene Rezirkulations-Bewässerungsanlagen, Regenwasser-Rückhaltebecken, präzise Nährlösungsdosierung sowie digitale Sensorik und Jungbetriebs-Übernahmen (Hofnachfolge) investieren. Je nach Maßnahmenteil und Junglandwirte-Qualifikation (Gärtnermeister / Techniker / Agrarstudium) erreichen die direkten Zuschüsse 20 % bis 40 % der förderfähigen Netto-Investition.",
            ),
            (
                "Zuständigkeit AELF, iBALIS-Betriebsnummer & Fachliche Förderprüfung",
                "Die Antragstellung erfolgt über das jeweils zuständige Amt für Ernährung, Landwirtschaft und Forsten (AELF, z. B. AELF Fürth-Uffenheim für das Nürnberger Knoblauchsland oder AELF Kempten/München für Südbayern). Betriebe benötigen eine aktive bayerische Betriebsnummer (iBALIS), einen tragfähigen Investitions- und Liquiditätsplan nach GartMstrV-Standard sowie drei vergleichbare Fachangebote bei größeren Gewerken.",
            ),
            (
                "Klare Förderabgrenzung: BaySL (Kultur- & Wassertechnik) neben BLE (Wärmepumpe & Energie)",
                "Da EU-Beihilferecht Doppelförderungen derselben Rechnung strikt untersagt, trennen bayerische Gartenbaubetriebe Großprojekte sauber in getrennte Leistungsmodule: Heizungs-Dekarbonisierung, Wärmepumpen-Entfeuchtung und Pufferspeicher laufen über das BLE-Bundesprogramm Energieeffizienz (bis 40 %), während geschlossene Ebbe-Flut-/Tropfbewässerung, Wasseraufbereitung und Digitalisierung gesondert über BaySL beantragt werden.",
            ),
        ],
    },
    {
        "slug": "netherlands-sde-plus-plus-mei-glastuinbouw-geothermal-heat-pump-guide.html",
        "lang": "en",
        "country": "NL",
        "priority_ids": [
            "NL-RVO-SDE",
            "NL-RVO-MEI",
            "NL-RVO-EG",
            "NL-RVO-EIA-MIA",
            "NL-RVO-SWG",
            "NL-ZH-GREENPORT-WESTLAND-WARMTE",
        ],
        "cluster_id": "NL-ZH-WESTLAND",
        "flag": "🇳🇱",
        "short_label": "Netherlands RVO SDE++ & MEI Glastuinbouw Walkthrough",
        "hub_label": "Netherlands RVO SDE++, MEI & EIA 40% Walkthrough (Geothermal & Heat Pumps)",
        "title": "Netherlands SDE++ & MEI Greenhouse Geothermal Heat-Pump | Inwoovation",
        "h1": "Netherlands Glastuinbouw SDE++, MEI & EIA 40% Walkthrough: Geothermal, Semi-Closed ATUs & Heat Pumps",
        "meta_desc": "Technical walkthrough of Dutch RVO Glastuinbouw subsidies: SDE++ 12–15yr heat feed-in, MEI/EG capital grants (up to 40%), and EIA 40% tax relief for Venlo growers.",
        "focus_keywords": "RVO SDE++ greenhouse geothermal heat pump, MEI subsidie glastuinbouw Westland, EIA 40 percent energy investment deduction Venlo, Kas als Energiebron",
        "default_capex": 920000,
        "default_grant_pct": 45,
        "default_savings": 196000,
        "sim_capex_m2": 105,
        "sim_area_ha": 3.0,
        "currency_code": "EUR",
        "nav_country": "NL",
        "nav_query": "SDE",
        "nav_category": "renewables",
        "climate_link": "/climate/westland-netherlands-greenhouse-climate-guide.html",
        "tool_link": "/tools/regional-climate-subsidy-capex-payback-simulator.html?cluster=NL-ZH-WESTLAND&grantPct=45&capex=105&area=3.0",
        "article_link": "/articles/article-67-geothermal-district-heating-industrial-heat-pumps-greenhouse.html",
        "walkthrough_title": "🇳🇱 Dutch RVO Glastuinbouw Architecture: SDE++ Operating Subsidy + MEI CAPEX + EIA Tax Shield",
        "walkthrough_sections": [
            (
                "SDE++ (Stimulering Duurzame Energieproductie en Klimaattransitie) Operating Tariff Mechanics",
                "Unlike upfront CAPEX grants, RVO SDE++ compensates Dutch commercial growers for the unprofitable gap between renewable heat production cost (basisbedrag) and the wholesale market energy price (correctiebedrag) across 12 to 15 years per verified MWh of renewable heat or avoided tonne of CO₂. Eligible Venlo greenhouse technologies include deep geothermal doublets (aardwarmte), industrial air/water/aquifer heat pumps (≥ 0.5 MW_th), solar thermal collector fields, and industrial electrode Power-to-Heat boilers operating during negative EPEX SPOT hours.",
            ),
            (
                "MEI & EG Capital Grants for Het Nieuwe Telen (Next Generation Growing)",
                "Under Kas als Energiebron (RVO + Glastuinbouw Nederland), the Marktintroductie Energie-innovaties (MEI) and Energie-efficiëntie Glastuinbouw (EG) schemes award direct CAPEX subsidies (typically 25%–40%) for high-impact retrofits including semi-closed Air Treatment Units (ATUs) with latent heat recovery, triple thermal/blackout screen systems, dehumidification heat exchangers, and high-efficacy full-LED lighting installations with dimmable spectrum control.",
            ),
            (
                "Fiscal Amplification via EIA (40% Deduction) & MIA/Vamil Groenlabel Kas",
                "Investments listed on the annual RVO Energielijst qualify for Energie-investeringsaftrek (EIA), allowing growers to deduct 40% of eligible hardware and installation costs from taxable profit on top of standard depreciation (generating ~10% net cash-flow benefit at standard corporate tax rates). Crucially, EIA notifications must be submitted via eHerkenning to RVO strictly within 3 months of signing the vendor purchase agreement.",
            ),
        ],
    },
    {
        "slug": "uk-defra-fetf-improving-farm-productivity-greenhouse-robotics-led-guide.html",
        "lang": "en",
        "country": "GB",
        "priority_ids": [
            "GB-ENG-DEFRA-FETF",
            "GB-ENG-DEFRA-IFP-SOLAR-ROBOTICS",
            "GB-SCT-AGRI-TRANSFORMATION",
            "GB-WLS-HORTICULTURE-DEV",
        ],
        "cluster_id": "GB-ENG-THANET",
        "flag": "🇬🇧",
        "short_label": "UK DEFRA FETF & Improving Farm Productivity Walkthrough",
        "hub_label": "UK DEFRA FETF & Improving Farm Productivity Walkthrough (Robotics, Solar & LEDs)",
        "title": "UK DEFRA FETF & Farm Productivity Greenhouse Robotics Guide | Inwoovation",
        "h1": "UK DEFRA FETF & Improving Farm Productivity Grant Walkthrough: Glasshouse Robotics, Solar PV & LEDs",
        "meta_desc": "Walkthrough of UK DEFRA Farming Equipment & Technology Fund (FETF) and Improving Farm Productivity grants (up to GBP 500k) for glasshouse robotics, LEDs & solar.",
        "focus_keywords": "DEFRA FETF horticulture glasshouse items, Improving Farm Productivity grant UK greenhouse robotics, DEFRA rooftop solar BESS grant, Lea Valley Thanet Earth grants",
        "default_capex": 480000,
        "default_grant_pct": 50,
        "default_savings": 104000,
        "sim_capex_m2": 90,
        "sim_area_ha": 2.0,
        "currency_code": "GBP",
        "nav_country": "GB",
        "nav_query": "DEFRA",
        "nav_category": "smartfarm",
        "climate_link": "/climate/westland-netherlands-greenhouse-climate-guide.html",
        "tool_link": "/tools/regional-climate-subsidy-capex-payback-simulator.html?cluster=GB-ENG-THANET&grantPct=50&capex=90&area=2.0",
        "article_link": "/articles/article-81-venlo-heat-pump-latent-dehumidification-enthalpy-recovery-subsidy-payback.html",
        "walkthrough_title": "🇬🇧 UK DEFRA RPA Dual-Track Architecture: FETF Prescriptive Grants vs. IFP Large CAPEX",
        "walkthrough_sections": [
            (
                "Track 1 — DEFRA Farming Equipment and Technology Fund (FETF Productivity Items)",
                "Administered by the Rural Payments Agency (RPA), FETF awards fast-track fixed-specification grants (GBP 1,000 to GBP 25,000–50,000 per round at 40%–60% standardized reference cost) for listed horticultural equipment including robotic transplanters, automated tray-filling/seeding lines, optical grading cameras, substrate EC/pH inline dosing skids, and precision irrigation boom manifolds. Every item must match the exact published RPA FETF technical specification sheet.",
            ),
            (
                "Track 2 — Improving Farm Productivity (IFP) for Autonomous Robotics, LEDs & Rooftop Solar",
                "For commercial glasshouses in Kent (Thanet), Lea Valley, East Yorkshire, and Lancashire scaling above GBP 35,000 CAPEX, DEFRA Improving Farm Productivity awards 25%–50% grants up to GBP 500,000 for robotic harvesting/spraying platforms, automated packinghouse vision robotics, variable-spectrum horticultural LED upgrades, and rooftop solar PV paired with on-farm Battery Energy Storage Systems (BESS). Two-stage applications start with an online Eligibility Checker before invited Full Applications.",
            ),
            (
                "UK Devolved Equivalents (Scotland FFIS & Wales Horticulture Development Scheme)",
                "Protected growers outside England access parallel non-repayable capital schemes through the Scottish Government Future Farming Investment Scheme (FFIS) and the Welsh Government Horticulture Development Scheme, all enforcing strict RPA/government written Grant Funding Agreement (GFA) execution before placing binding vendor purchase orders or paying deposits.",
            ),
        ],
    },
    {
        "slug": "switzerland-klik-co2-compensation-gewaechshaus-waermepumpe-guide.html",
        "lang": "en",
        "country": "CH",
        "priority_ids": [
            "CH-FED-KLIK-GEWAECHSHAUSHEIZUNG",
            "CH-FED-BLW-SVV-GEWAECHSHAUS",
            "CH-TG-ENERGIE-UNTERGLAS",
            "CH-ZH-ENERGIEFOERDERUNG-GEWAECHSHAUS",
            "CH-BE-AG-SEELAND-GARTENBAU-ENERGIE",
        ],
        "cluster_id": "CH-TG-BODENSEE",
        "flag": "🇨🇭",
        "short_label": "Switzerland Stiftung KliK CO₂ & Heat-Pump Walkthrough",
        "hub_label": "Switzerland Stiftung KliK CO2 & BLW Walkthrough (Fossil-Free Heat Pumps in CHF)",
        "title": "Switzerland Stiftung KliK Greenhouse Heat-Pump CO2 Guide | Inwoovation",
        "h1": "Switzerland Stiftung KliK CO₂ Compensation, BLW & Cantonal Greenhouse Heat-Pump Grant Walkthrough",
        "meta_desc": "Walkthrough of Swiss Stiftung KliK fossil-free greenhouse heating compensation (CHF/tCO2), AgroCleanTech audits, BLW SVV credits & cantonal heat-pump grants.",
        "focus_keywords": "Stiftung KliK Gewächshaus Wärmepumpe, Switzerland greenhouse CO2 compensation CHF, AgroCleanTech greenhouse fossil-free, BLW Strukturverbesserungen Gemüsebau",
        "default_capex": 720000,
        "default_grant_pct": 40,
        "default_savings": 152000,
        "sim_capex_m2": 115,
        "sim_area_ha": 2.0,
        "currency_code": "CHF",
        "nav_country": "CH",
        "nav_query": "KliK",
        "nav_category": "renewables",
        "climate_link": "/climate/nuernberg-knoblauchsland-bavaria-greenhouse-climate-guide.html",
        "tool_link": "/tools/regional-climate-subsidy-capex-payback-simulator.html?cluster=CH-TG-BODENSEE&grantPct=40&capex=115&area=2.0",
        "article_link": "/articles/article-82-thermal-buffer-tank-stratification-richardson-number-chp-heat-pump-dispatch.html",
        "walkthrough_title": "🇨🇭 Swiss Stiftung KliK Carbon-Offset Revenue + BLW SVV Zero-Interest Credit Architecture",
        "walkthrough_sections": [
            (
                "Stiftung KliK / ProCalor Fossil-Free Greenhouse Heating Compensation (CHF per tCO₂)",
                "Under Switzerland's federal CO₂ Act, Stiftung KliK (Climate Protection and Carbon Offset Foundation) together with AgroCleanTech compensates Swiss vegetable, berry, and ornamental nurseries converting oil or natural-gas greenhouse boilers to industrial heat pumps, wood-chip biomass boilers, lake/groundwater thermal loops, or industrial waste-heat networks. Growers receive metered performance payments per verified tonne of avoided CO₂ over the crediting period, directly augmenting Switzerland's high CHF 120/tCO₂ fossil heating levy savings.",
            ),
            (
                "Stacking Cantonal Energy Rebates (Thurgau, Zürich, Bern Seeland, Aargau) & BLW SVV",
                "Because Swiss energy subsidies are structured across federal and cantonal tiers, nurseries must coordinate their cantonal Förderprogramm Energie application (e.g., Kanton Thurgau, Kanton Zürich, or Berner Seeland) alongside Stiftung KliK's mandatory non-double-counting attestation before signing contracts. Simultaneously, Federal Office for Agriculture (BLW) Strukturverbesserungsverordnung (SVV) provides zero-interest Investitionskredite (IK) for modernized glasshouse envelopes, rainwater cisterns, and closed-loop irrigation.",
            ),
            (
                "Engineering Prerequisite: Stratified Thermal Buffer & Low-Temp Hydronics",
                "High Swiss alpine-foothill heating degree-hours (Bodensee/Thurgau/Seeland) reward 3-port stratified hot-water buffer tanks (Richardson number Ri > 10) that let heat pumps deliver 42–52 °C base-load heat at SCOP ≥ 4.5 while preserving high-temperature boiler or biomass peak capacity for sub-zero radiative frost nights.",
            ),
        ],
    },
    {
        "slug": "canada-ontario-scarp-saveonenergy-greenhouse-led-screen-rebate-guide.html",
        "lang": "en",
        "country": "CA",
        "region_prefix": ("CA-ON",),
        "priority_ids": [
            "CA-ON-IESO-SAVEONENERGY-CEA-LED",
            "CA-ON-OMAFRA-OGCII-LEAMINGTON",
            "CA-ON-ENBRIDGE-GREENHOUSE-THERMAL",
            "CA-AAFC-ACT",
            "CA-ON-LEAMINGTON-KINGSVILLE-CEA-INFRA",
        ],
        "cluster_id": "CA-ON-LEAMINGTON",
        "flag": "🇨🇦",
        "short_label": "Canada Ontario SCAP & Save on Energy LED/Screen Walkthrough",
        "hub_label": "Canada Ontario SCAP, Save on Energy & Enbridge Walkthrough (Leamington CEA)",
        "title": "Ontario Save on Energy & SCAP Greenhouse LED Rebate Guide | Inwoovation",
        "h1": "Canada & Ontario Commercial Greenhouse Grant Walkthrough: Save on Energy LED, Enbridge Screens & SCAP/AAFC",
        "meta_desc": "Walkthrough of Ontario Leamington/Kingsville greenhouse grants: IESO Save on Energy horticultural LED incentives, Enbridge thermal curtain rebates & AAFC ACT.",
        "focus_keywords": "Save on Energy horticultural LED rebate Ontario, Enbridge greenhouse thermal curtain rebate, Leamington Kingsville greenhouse grants OMAFRA SCAP, AAFC ACT greenhouse",
        "default_capex": 780000,
        "default_grant_pct": 45,
        "default_savings": 168000,
        "sim_capex_m2": 95,
        "sim_area_ha": 2.5,
        "currency_code": "CAD",
        "nav_country": "CA",
        "nav_query": "Ontario",
        "nav_category": "energy",
        "climate_link": "/climate/leamington-ontario-canada-greenhouse-guide.html",
        "tool_link": "/tools/regional-climate-subsidy-capex-payback-simulator.html?cluster=CA-ON-LEAMINGTON&grantPct=45&capex=95&area=2.5",
        "article_link": "/articles/article-22-hps-vs-led-supplemental-lighting.html",
        "walkthrough_title": "🇨🇦 Ontario Leamington/Kingsville Triple-Stack: IESO Save on Energy + Enbridge + SCAP/AAFC",
        "walkthrough_sections": [
            (
                "IESO Save on Energy Retrofit & Custom CEA Horticultural Lighting Incentives",
                "Essex County (Leamington & Kingsville) represents North America's highest concentration of commercial Venlo glasshouses. Ontario's IESO Save on Energy Retrofit and Custom Commercial Agriculture tracks deliver substantial CAD incentives for migrating 1,000 W HPS toplighting to DLC QPL horticultural LEDs (≥ 3.0–3.6 µmol/J), installing dynamic dimming controls, and upgrading circulation fans or dehumidification drives—cutting winter evening peak demand while avoiding costly transformer feeder upgrades.",
            ),
            (
                "Enbridge Gas Commercial Greenhouse Thermal Curtain & Condensing Boiler Rebates",
                "Enbridge Gas provides dedicated agricultural natural-gas conservation rebates per square foot of newly installed single or double energy/blackout curtains (simultaneously satisfying Essex municipal light-abatement bylaws), condensing flue-gas economizers, under-gutter heat recovery loops, and stratified thermal storage buffers.",
            ),
            (
                "Federal-Provincial Stacking: Sustainable CAP (SCAP) & AAFC Clean Tech Adoption",
                "Ontario growers stack utility rebates (IESO + Enbridge) with Sustainable Canadian Agricultural Partnership (SCAP / OMAFRA) cost-share intakes and Agriculture and Agri-Food Canada (AAFC) Agricultural Clean Technology Adoption grants (up to 50% cost-share for eligible renewable/efficiency hardware), subject to standard federal-provincial stacking caps (typically 75%–85% combined public funding ceiling).",
            ),
        ],
    },
    {
        "slug": "australia-victoria-agtech-energy-efficiency-greenhouse-grant-guide.html",
        "lang": "en",
        "country": "AU",
        "priority_ids": [
            "AU-VIC-AGVIC-ONFARM-ENERGY-ELECTRIFICATION",
            "AU-FED-CEFC-AGRIBUSINESS-CLEAN-ENERGY",
            "AU-NSW-RAA-FARM-INNOVATION-FUND",
            "AU-QLD-QRIDA-SUSTAINABILITY-LOAN",
        ],
        "cluster_id": "AU-VIC-SHEPPARTON",
        "flag": "🇦🇺",
        "short_label": "Australia Victoria AgTech & VEU Greenhouse Walkthrough",
        "hub_label": "Australia Victoria AgTech, VEU & CEFC Walkthrough (Heat Pumps, Solar & BESS)",
        "title": "Australia Victoria AgTech & VEU Greenhouse Grant Guide | Inwoovation",
        "h1": "Australia & Victoria Protected Cropping Grant Walkthrough: Agriculture Victoria, VEU Rebates & CEFC Green Loans",
        "meta_desc": "Walkthrough of Victorian & Australian greenhouse energy incentives: Agriculture Victoria AgTech/energy grants, VEU heat-pump certificates & CEFC agribusiness finance.",
        "focus_keywords": "Agriculture Victoria greenhouse energy grant, Victorian Energy Upgrades heat pump protected cropping, CEFC agribusiness clean energy loan Australia, Goulburn Valley glasshouse",
        "default_capex": 640000,
        "default_grant_pct": 40,
        "default_savings": 134000,
        "sim_capex_m2": 85,
        "sim_area_ha": 2.0,
        "currency_code": "AUD",
        "nav_country": "AU",
        "nav_query": "Victoria",
        "nav_category": "energy",
        "climate_link": "/climate/virginia-adelaide-plains-australia-guide.html",
        "tool_link": "/tools/regional-climate-subsidy-capex-payback-simulator.html?cluster=AU-VIC-SHEPPARTON&grantPct=40&capex=85&area=2.0",
        "article_link": "/articles/article-72-semi-closed-greenhouse-mollier-psychrometrics-latent-heat.html",
        "walkthrough_title": "🇦🇺 Victoria & Federal Australia Capital Stack: AgVic Grants + VEU VEECs + CEFC Discounted Finance",
        "walkthrough_sections": [
            (
                "Agriculture Victoria On-Farm Energy, Electrification & AgTech Grants",
                "Commercial protected-cropping operations across the Goulburn Valley (Shepparton), Mornington Peninsula, Werribee South, and Yarra Valley can leverage Agriculture Victoria energy-assessment and on-farm energy/electrification intakes to co-fund solar PV + BESS microgrids, thermal energy screens, variable-speed fertigation pumps, automated climate telemetry, and electric heat-pump conversions displacing LPG and natural gas boilers.",
            ),
            (
                "Victorian Energy Upgrades (VEU) Project-Based Activities (PBA) & VEEC Creation",
                "Through accredited VEU providers (APs), commercial greenhouses generating verifiable electricity or gas reductions via high-COP heat pumps, refrigerated dehumidification heat recovery, or thermal curtain retrofits create tradable Victorian Energy Efficiency Certificates (VEECs). Under Project-Based Activities (PBA) M&V, VEEC revenue upfront offsets 15%–35% of eligible equipment hardware costs.",
            ),
            (
                "Concessional Debt Compression via CEFC Clean Energy Agribusiness Finance",
                "For multi-hectare glasshouse expansions exceeding AUD 1M–15M, the federal Clean Energy Finance Corporation (CEFC) partners with major Australian agribusiness lenders (NAB, Rabobank, CBA, ANZ) to deliver interest-rate discounts (typically 0.50%–1.15% p.a.) on eligible energy-efficient protected-cropping structures, solar+BESS installations, and low-carbon heating infrastructure.",
            ),
        ],
    },
    {
        "slug": "france-franceagrimer-serre-cee-pompe-a-chaleur-ecran-thermique-guide.html",
        "lang": "en",
        "country": "FR",
        "priority_ids": [
            "FR-AGRIMER-SERRE",
            "FR-FAM-SERRE-DECARBONATION",
            "FR-ADEME-FONDS-CHALEUR-SERRE",
            "FR-BRE-FINISTERE-HAUT-LEON-SERRES",
            "FR-PDL-NANTES-MARAICHAGE-SOBRIETE",
        ],
        "cluster_id": None,
        "flag": "🇫🇷",
        "short_label": "France FranceAgriMer, ADEME & CEE Serres Walkthrough",
        "hub_label": "France FranceAgriMer, CEE & ADEME Walkthrough (Heat Pumps & Thermal Screens)",
        "title": "France FranceAgriMer & CEE Greenhouse Heat-Pump Grant | Inwoovation",
        "h1": "France Protected Horticulture Walkthrough: FranceAgriMer Serres, CEE Thermal Screen Premiums & ADEME Fonds Chaleur",
        "meta_desc": "Walkthrough of French greenhouse subsidies (Brittany, Loire, PACA): FranceAgriMer decarbonization grants (40%), CEE AGRI-TH thermal screen primes & ADEME Fonds Chaleur.",
        "focus_keywords": "FranceAgriMer subvention serre pompe a chaleur, CEE AGRI-TH ecran thermique serre, ADEME Fonds Chaleur serre maraichere, Bretagne Finistere Nantes serre subvention",
        "default_capex": 620000,
        "default_grant_pct": 40,
        "default_savings": 126000,
        "sim_capex_m2": 85,
        "sim_area_ha": 2.0,
        "currency_code": "EUR",
        "nav_country": "FR",
        "nav_query": "FranceAgriMer",
        "nav_category": "energy",
        "climate_link": "/climate/brittany-finistere-france-tomato-cluster-guide.html",
        "tool_link": "/tools/global-agri-subsidy-grant-navigator.html?country=FR&q=FranceAgriMer&category=energy",
        "article_link": "/articles/article-61-thermal-screen-gap-transpiration-latent-heat-greenhouse-energy.html",
        "walkthrough_title": "🇫🇷 French Serre Decarbonization Stack: FranceAgriMer + CEE Fiches AGRI-TH + ADEME Fonds Chaleur",
        "walkthrough_sections": [
            (
                "FranceAgriMer Plan de Souveraineté & Modernisation des Serres (30%–40% + JA Bonus)",
                "Under France 2030 and the Plan de Souveraineté Fruits et Légumes, FranceAgriMer administers direct capital grants (30%–40% base rate, with +10% bonus for Jeunes Agriculteurs / young growers and cooperative producer organizations) covering semi-closed Venlo glasshouses, air-to-water and dehumidification heat pumps, double thermal/shade screens, rainwater collection reservoirs, and closed-loop nutrient disinfection units.",
            ),
            (
                "Certificats d'Économies d'Énergie (CEE — Fiches Standardisées AGRI-TH)",
                "France's unique CEE white-certificate market provides immediate private utility premiums (primes CEE in EUR/kWh cumac) for standardized greenhouse measures—most notably double thermal screens (AGRI-TH-104), condensing heat-recovery economizers, dehumidification heat pumps (AGRI-TH-109 / AGRI-TH-119), and insulated hot-water buffer tanks. Crucially, the CEE prime agreement (cadre contribution) MUST be signed with an obligé/delegataire BEFORE signing any equipment vendor quote (devis).",
            ),
            (
                "ADEME Fonds Chaleur & Regional PCAE / FEADER Co-Financing",
                "Large tomato and cucumber hubs across Finistère/Haut-Léon (Brittany), Nantes/Loire-Atlantique, and PACA can combine ADEME Fonds Chaleur grants (targeting biomass boilers, geothermal, and industrial waste-heat connections exceeding 1,200 MWh/yr) with regional PCAE/FEADER envelopes while observing EU agricultural state-aid ceilings (40%–65% depending on measure and region).",
            ),
        ],
    },
    {
        "slug": "japan-maff-shisetsu-engei-heatpump-subsidy-roi-walkthrough.html",
        "lang": "en",
        "country": "JP",
        "priority_ids": [
            "JP-MAFF-FUEL-SAFETY",
            "JP-MAFF-MIDORI-GX",
            "JP-MAFF-STRONG-AGRI",
            "JP-MAFF-SMART",
            "JP-METI-SII-PFAL",
            "JP-NARO-BRAIN-SMART",
        ],
        "cluster_id": "JP-08-TSUKUBA",
        "flag": "🇯🇵",
        "short_label": "Japan MAFF Shisetsu-Engei Heat-Pump ROI Walkthrough",
        "hub_label": "Japan MAFF Shisetsu-Engei Heat-Pump & GX Subsidy ROI Walkthrough (EN)",
        "title": "Japan MAFF Greenhouse Heat-Pump Subsidy ROI Walkthrough | Inwoovation",
        "h1": "Japan MAFF Shisetsu-Engei (Facility Horticulture) Hybrid Heat-Pump & Multi-Layer Screen Subsidy ROI Walkthrough",
        "meta_desc": "Walkthrough of Japan MAFF 50% greenhouse heat-pump & Midori GX subsidies, fuel safety net rules, prefectural top-ups (Aichi, Kochi, Ibaraki) & JPY payback.",
        "focus_keywords": "Japan MAFF greenhouse heat pump subsidy 50%, Shisetsu Engei energy saving grant Japan, Midori Green Food System GX greenhouse, Tsukuba Aichi Kochi horticulture ROI",
        "default_capex": 68000000,
        "default_grant_pct": 50,
        "default_savings": 14800000,
        "sim_capex_m2": 90,
        "sim_area_ha": 1.5,
        "currency_code": "JPY",
        "nav_country": "JP",
        "nav_query": "MAFF",
        "nav_category": "energy",
        "climate_link": "/climate/aichi-toyohashi-japan-protected-agriculture-guide.html",
        "tool_link": "/tools/regional-climate-subsidy-capex-payback-simulator.html?cluster=JP-08-TSUKUBA&grantPct=50&capex=90&area=1.5",
        "article_link": "/articles/article-81-venlo-heat-pump-latent-dehumidification-enthalpy-recovery-subsidy-payback.html",
        "walkthrough_title": "🇯🇵 Japan MAFF Shisetsu-Engei 50% Grant Architecture & Hybrid Heat-Pump Engineering ROI",
        "walkthrough_sections": [
            (
                "MAFF 1/2 (50%) Capital Cost-Share Tracks: Power-Up, Midori GX & Fuel Safety Net",
                "Japan's Ministry of Agriculture, Forestry and Fisheries (MAFF) co-funds up to 50% (1/2) of eligible equipment CAPEX through flagship programs including the Production Area Power-Up Grant (Sanchi Seisan Kiban Power-Up), the Midori Green Food System GX Decarbonization Grant, and the Facility Horticulture Fuel Price Safety Net energy-saving track. Eligible packages prioritize hybrid agricultural heat pumps (paired with existing Bunker-A heavy-oil boilers for sub-zero peak backup), triple aluminum-polyolefin thermal curtains, integrated CO₂/VPD climate computers, and closed-loop nutrient recirculation.",
            ),
            (
                "Mandatory 15%–30% Fossil-Fuel Reduction Plan & Regional Agricultural Consortium Filing",
                "To qualify under MAFF fuel-saving guidelines, growers join a local agricultural council or JA/municipal consortium and submit a verified 3-year fuel-reduction plan committing to ≥ 15% (often ≥ 20%–30% for priority ranking) reduction in Bunker-A oil or kerosene consumption per unit floor area. Prefectures such as Aichi (Toyohashi/Tahara), Ibaraki (Tsukuba), Kochi, Kumamoto, and Shizuoka frequently layer 1/6 to 1/3 prefectural/municipal add-on grants on top of national funding.",
            ),
            (
                "Strict Pre-Award Construction Ban (Kofu Kettei-Mae Chakko Kinshi) & Payback Compression",
                "Like EU and US statutory programs, Japanese public-grant accounting strictly disqualifies any equipment ordered or installed prior to official issuance of the Grant Award Decision Notice (Kofu Kettei Tsuchisho). With 50% MAFF cost-share applied to a 1.5 ha hybrid heat-pump + triple-curtain retrofit in the Ibaraki/Aichi climate belt, grower net equity payback compresses from ~5.6 years down to ~2.3–2.8 years.",
            ),
        ],
    },
]


def _clean_currency_for_html(text: str, lang: str) -> str:
    """Prevent double-$ on one line from matching LaTeX regexes and strip Hangul on EN/DE/JA pages."""
    if not text:
        return ""
    cleaned = DOLLAR_AMOUNT_RE.sub(r"USD \1", str(text))
    if lang in ("en", "de", "ja"):
        cleaned = re.sub(r"\s*\([^)]*[가-힣][^)]*\)", "", cleaned)
        cleaned = HANGUL_RE.sub("", cleaned)
        cleaned = re.sub(r"\s{2,}", " ", cleaned).strip(" ·-|,")
    return cleaned.strip()


def _is_airgap_safe_kr_program(prog: dict[str, Any]) -> bool:
    """Exclude municipal Daejeon/Yuseong pilot rows on new static HTML pages for strict location air-gap."""
    pid = str(prog.get("id", "")).upper()
    if pid.startswith("KR-DJ"):
        return False
    blob = f"{prog.get('regionName', '')} {prog.get('name', '')}".lower()
    return ("yuseong" not in blob) and ("유성" not in blob)


def _select_programs(all_programs: list[dict[str, Any]], spec: dict[str, Any]) -> list[dict[str, Any]]:
    country = spec["country"]
    matches = [p for p in all_programs if p.get("country") == country]
    if country == "KR":
        matches = [p for p in matches if _is_airgap_safe_kr_program(p)]
    priority_ids: list[str] = list(spec.get("priority_ids") or [])
    priority_set = set(priority_ids)
    reg_prefixes = spec.get("region_prefix")
    if reg_prefixes:
        filtered = [
            p for p in matches
            if str(p.get("region", "")).startswith(reg_prefixes)
            or p.get("id") in priority_set
            or p.get("id") in ("US-USDA-REAP", "US-FED-USDA-REAP", "US-NRCS-EQIP", "US-IRS-179D-48E")
        ]
        if filtered:
            matches = filtered
    if priority_ids:
        order_map = {pid: i for i, pid in enumerate(priority_ids)}
        matches = sorted(matches, key=lambda p: (0, order_map[p["id"]]) if p.get("id") in order_map else (1, 0))
    return matches


def _resolve_climate(clusters_by_id: dict[str, dict[str, Any]], spec: dict[str, Any]) -> dict[str, Any]:
    cid = spec.get("cluster_id")
    if cid and cid in clusters_by_id:
        return clusters_by_id[cid]
    return SYNTHETIC_CLIMATE_FALLBACKS[spec["country"]]


def _build_faqs(spec: dict[str, Any], progs: list[dict[str, Any]], clim: dict[str, Any]) -> list[tuple[str, str]]:
    lang = spec["lang"]
    count = len(progs)
    top_names = ", ".join(
        _clean_currency_for_html(p.get("name", ""), lang) for p in progs[:3] if _clean_currency_for_html(p.get("name", ""), lang)
    )
    hdh = f"{int(round(clim['heatingDegreeHours19_5C'])):,}"
    lat_mwh = f"{clim['latentRecoverableMWhPerHa']:.1f}"
    th_mwh = f"{clim['thermalDemandMWhPerHa']:.1f}"
    pct = spec["default_grant_pct"]
    ccy = spec["currency_code"]

    if lang == "de":
        return [
            (
                f"Wie hoch ist der maximale Zuschuss für Gewächshaus-Wärmepumpen und Energieschirme in Deutschland ({count} Programme)?",
                f"Im BLE-Bundesprogramm zur Steigerung der Energieeffizienz und CO2-Einsparung in Landwirtschaft und Gartenbau werden Einzelmaßnahmen wie Energieschirme und LED-Belichtung mit bis zu 30 % sowie systemische Abwärme-, Geothermie- und Wärmepumpenkonzepte (nach Energieberatung DIN V 18599) mit bis zu 40 % bis 55 % bezuschusst. Ergänzend greifen Länderprogramme wie das Bayerische Sonderprogramm Landwirtschaft (BaySL) und NRW-Agrarinvestitionsförderungen.",
            ),
            (
                "Warum muss der Förderantrag zwingend vor Vertragsabschluss gestellt werden (Verbot des vorzeitigen Maßnahmenbeginns)?",
                "Im gesamten deutschen und europäischen Zuwendungsrecht (BLE, Rentenbank, StMELF Bayern, LWK NRW) gilt strikt: Eine verbindliche Bestellung, Auftragsvergabe oder Anzahlung vor Erhalt des Zuwendungsbescheids bzw. der schriftlichen Förderunschädlichkeitsbestätigung führt zum vollständigen Förderausschluss.",
            ),
            (
                f"Wie beeinflusst das regionale ERA5-Klima ({hdh} Heizgradstunden) die Amortisation im deutschen Unterglasgartenbau?",
                f"Bei {hdh} Heizgradstunden (Basis 19,5 °C) und einem Jahreswärmebedarf von rund {th_mwh} MWh/ha gehen durch klassische Firstlüftung etwa {lat_mwh} MWh/ha an latenter Transpirationswärme verloren. Eine Kondensations-Wärmepumpe mit {pct} % Investitionszuschuss verkürzt die dynamische Amortisationszeit in {ccy} typischerweise von über 6,5 Jahren auf 2,6 bis 3,8 Jahre.",
            ),
        ]
    if lang == "ja":
        return [
            (
                f"日本の施設園芸・スマート温室で利用できる主な補助金制度（検証済み{count}件）と補助率は？",
                "農林水産省の「産地生産基盤パワーアップ事業（収益性向上対策・新市場獲得対策）」や「みどりの食料システム戦略推進交付金」、各都道府県の単独加算事業により、農業用ハイブリッドヒートポンプ、多層保温カーテン、炭酸ガス施用機、統合環境制御盤の導入に対して原則1/2以内（条件により最大50〜60%相当）の補助が適用されます。",
            ),
            (
                "補助金申請において発注・契約タイミング（交付決定前着工の禁止）で注意すべき点は？",
                "国庫補助事業および県単補助事業では、原則として「交付決定通知書」を受領する前に業者と本契約・発注・着工を行った設備は補助対象外となります。必ず地域のJA・普及指導センター・市町村農政課と事前協議を行い、事業計画承認および交付決定後に発注してください。",
            ),
            (
                f"8,760時間ERA5気象データ（暖房度時 {hdh} °C·h）に基づくヒートポンプ導入の投資回収効果は？",
                f"1ヘクタールあたり年間約 {th_mwh} MWh の暖房負荷および {lat_mwh} MWh の潜熱回収ポテンシャルがある園芸産地では、COP 4.2〜4.8のヒートポンプと多層カーテンを補助率 {pct}% で導入することで、A重油・LNGボイラー比で燃料費を大幅削減し、投資回収期間を約2.5〜3.7年に短縮できます。",
            ),
        ]
    if lang == "ko":
        return [
            (
                f"대한민국 시설원예·스마트팜 보조사업(검증 {count}개 트랙)의 주요 국고·지방비 보조율은 얼마인가요?",
                "농림축산식품부 스마트팜 ICT 융복합 확산사업은 국비·지방비·융자를 결합해 총사업비의 50% 보조(융자 30%, 자부담 20%)가 표준이며, 농업에너지이용효율화사업의 지열·수열·폐열 및 공기열 히트펌프·다겹보온커튼 패키지는 사업 유형에 따라 최대 50~80%(보조+저리융자 결합)까지 초기 자기자본 부담을 낮출 수 있습니다.",
            ),
            (
                "시·군 농업기술센터 및 농정과 보조금 신청 시 가장 흔한 탈락 사유(교부결정 전 사전 착공 금지)는 무엇인가요?",
                "모든 국고·지방비 보조사업은 지자체의 '보조금 교부결정 통지서' 수령 이전에 시공업체와 계약을 체결하거나 선금 송금·자재 발주·착공을 진행하면 보조금 관리에 관한 법률에 따라 전액 지원 대상에서 제외됩니다. 반드시 전년도 말~연초 사업공고 접수 및 대상자 확정·교부결정 이후 나라장터/표준계약 절차로 집행해야 합니다.",
            ),
            (
                f"연간 8,760시간 ERA5 기상 데이터(난방도시 {hdh} °C·h) 기준 히트펌프·제습 시스템의 투자회수기간은 어떻게 단축되나요?",
                f"연간 난방부하 약 {th_mwh} MWh/ha 및 잠열 회수 가능 에너지 {lat_mwh} MWh/ha 조건에서 등유·면세유 온풍기를 고효율 히트펌프 및 다겹보온스크린으로 전환하고 {pct}% 보조금을 적용하면, 자부담 초기 투자비가 절반 이하로 줄어들어 할인 후 투자회수기간이 평균 6년 이상에서 2.4~3.5년 이내로 압축됩니다.",
            ),
        ]
    return [
        (
            f"Which verified agricultural and greenhouse grant programs are active in {spec['short_label']} ({count} programs)?",
            f"Our verified statutory database tracks {count} active federal, regional/state, and utility cost-share programs for {spec['short_label']}, led by {top_names}. Eligible measures typically include high-COP heat pumps, closed-loop dehumidification, thermal energy screens, DLC-listed horticultural LED lighting, and recirculating drip fertigation.",
        ),
        (
            "Why must commercial growers avoid signing equipment purchase orders before formal grant award approval?",
            "Nearly every statutory agricultural grant agency (including USDA Rural Development REAP, NRCS EQIP, DEFRA FETF, German BLE, Dutch RVO MEI, Canadian AAFC, and East Asian MAFF/MAFRA programs) enforces a strict prior-approval rule: binding vendor deposits or construction started before official written grant agreement execution renders those CAPEX invoices ineligible.",
        ),
        (
            f"How does local 8,760-hour ERA5 meteorology ({hdh} heating degree-hours) change grant-adjusted heat-pump ROI?",
            f"In this climate zone ({th_mwh} MWh/ha annual thermal baseline and {lat_mwh} MWh/ha recoverable latent transpiration enthalpy), pairing a COP 4.5 hydronic heat-pump dehumidifier with a {pct}% capital cost-share grant reduces upfront Year-0 equity in {ccy} while preserving 100% of annual fuel and carbon-tax savings, compressing discounted payback to roughly 2.2–3.6 years.",
        ),
    ]


COMMON_STYLE = """
    <style>
      :root {
        --bg-deep: #0b0f19;
        --bg-card: rgba(15, 23, 42, 0.86);
        --border-subtle: rgba(148, 163, 184, 0.18);
        --accent-emerald: #10b981;
        --accent-cyan: #38bdf8;
        --accent-amber: #f59e0b;
        --text-main: #f8fafc;
        --text-muted: #94a3b8;
      }
      body { background: var(--bg-deep); color: var(--text-main); font-family: 'Plus Jakarta Sans', 'Inter', system-ui, sans-serif; margin: 0; line-height: 1.7; }
      .grant-wrap { max-width: 1180px; margin: 28px auto 64px; padding: 0 20px; }
      .grant-breadcrumb { font-size: 0.88rem; color: var(--text-muted); margin-bottom: 16px; display: flex; flex-wrap: wrap; gap: 8px; align-items: center; }
      .grant-breadcrumb a { color: var(--accent-cyan); text-decoration: none; font-weight: 600; }
      .grant-hero { background: linear-gradient(135deg, rgba(15, 23, 42, 0.95), rgba(30, 41, 59, 0.88)); border: 1px solid rgba(56, 189, 248, 0.28); border-radius: 20px; padding: 28px 30px; margin-bottom: 26px; box-shadow: 0 16px 40px rgba(0,0,0,0.35); }
      .grant-badge { display: inline-block; padding: 5px 12px; border-radius: 999px; background: rgba(16, 185, 129, 0.15); border: 1px solid rgba(16, 185, 129, 0.4); color: #34d399; font-size: 0.78rem; font-weight: 800; letter-spacing: 0.03em; margin-bottom: 12px; }
      .grant-hero h1 { font-family: 'Outfit', sans-serif; font-size: clamp(1.65rem, 3.4vw, 2.35rem); line-height: 1.25; margin: 0 0 12px 0; color: #ffffff; }
      .grant-hero p { color: #cbd5e1; margin: 0 0 16px 0; font-size: 1.02rem; }
      .kpi-strip { display: grid; grid-template-columns: repeat(auto-fit, minmax(190px, 1fr)); gap: 14px; margin: 20px 0 6px; }
      .kpi-box { background: rgba(2, 6, 23, 0.65); border: 1px solid var(--border-subtle); border-radius: 14px; padding: 14px 16px; }
      .kpi-val { font-family: 'Outfit', sans-serif; font-size: 1.4rem; font-weight: 800; color: #38bdf8; }
      .kpi-lbl { font-size: 0.78rem; color: var(--text-muted); text-transform: uppercase; letter-spacing: 0.04em; margin-top: 4px; }
      .panel-card { background: var(--bg-card); border: 1px solid var(--border-subtle); border-radius: 18px; padding: 26px 28px; margin-bottom: 24px; }
      .panel-card h2 { font-family: 'Outfit', sans-serif; font-size: 1.35rem; color: #f8fafc; margin: 0 0 12px 0; }
      .panel-card h3 { font-family: 'Outfit', sans-serif; font-size: 1.06rem; color: #38bdf8; margin: 16px 0 8px 0; }
      .grant-table-wrap { overflow-x: auto; border-radius: 12px; border: 1px solid var(--border-subtle); }
      table.grant-table { width: 100%; border-collapse: collapse; font-size: 0.88rem; min-width: 720px; }
      table.grant-table th { background: rgba(56, 189, 248, 0.12); color: #38bdf8; text-align: left; padding: 12px 14px; font-weight: 700; border-bottom: 1px solid var(--border-subtle); }
      table.grant-table td { padding: 12px 14px; border-bottom: 1px solid rgba(148, 163, 184, 0.1); color: #e2e8f0; vertical-align: top; }
      table.grant-table tr:last-child td { border-bottom: none; }
      .rate-pill { display: inline-block; padding: 3px 9px; border-radius: 8px; background: rgba(16, 185, 129, 0.16); color: #34d399; font-weight: 700; font-size: 0.8rem; }
      .sim-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 16px; margin-top: 14px; }
      .sim-field { background: rgba(2, 6, 23, 0.6); border: 1px solid var(--border-subtle); border-radius: 12px; padding: 14px; }
      .sim-field label { display: block; font-size: 0.82rem; font-weight: 700; color: #cbd5e1; margin-bottom: 6px; }
      .sim-field input[type="number"], .sim-field input[type="range"] { width: 100%; box-sizing: border-box; accent-color: #10b981; }
      .sim-field input[type="number"] { background: #0f172a; border: 1px solid rgba(56,189,248,0.35); color: #f8fafc; padding: 8px 10px; border-radius: 8px; font-size: 0.95rem; font-weight: 700; }
      .sim-out-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 12px; margin-top: 16px; }
      .sim-out { background: rgba(16, 185, 129, 0.09); border: 1px solid rgba(16, 185, 129, 0.35); border-radius: 12px; padding: 14px; }
      .sim-out .val { font-family: 'Outfit', sans-serif; font-size: 1.3rem; font-weight: 800; color: #34d399; }
      .sim-out .lbl { font-size: 0.78rem; color: #cbd5e1; margin-top: 4px; }
      .peer-links { display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 10px; margin-top: 12px; }
      .peer-links a { display: block; padding: 11px 14px; background: rgba(30, 41, 59, 0.75); border: 1px solid rgba(56, 189, 248, 0.22); border-radius: 10px; color: #f8fafc; text-decoration: none; font-size: 0.88rem; font-weight: 600; }
      .peer-links a:hover { border-color: #34d399; color: #34d399; }
      .faq-item { padding: 14px 0; border-bottom: 1px solid rgba(148, 163, 184, 0.12); }
      .faq-item:last-child { border-bottom: none; }
      .faq-item h3 { margin: 0 0 6px 0; color: #38bdf8; font-size: 1.02rem; }
      .faq-item p { margin: 0; color: #cbd5e1; font-size: 0.94rem; }
      .cta-btn { display: inline-block; padding: 11px 18px; border-radius: 10px; background: linear-gradient(135deg, #10b981, #0284c7); color: #ffffff; font-weight: 800; text-decoration: none; font-size: 0.92rem; margin-right: 10px; margin-top: 8px; }
      footer.grant-footer { text-align: center; color: var(--text-muted); font-size: 0.85rem; padding: 28px 16px 40px; border-top: 1px solid var(--border-subtle); margin-top: 36px; }
      footer.grant-footer a { color: #cbd5e1; text-decoration: none; margin: 0 6px; }
    </style>
"""


def _render_head(
    *,
    lang: str,
    title: str,
    canonical: str,
    meta_desc: str,
    keywords: str,
    json_ld_obj: dict[str, Any],
    alt_links: list[tuple[str, str]] | None = None,
) -> str:
    esc = html_lib.escape
    hreflang_tags = ""
    if alt_links:
        lines = [f'    <link rel="alternate" hreflang="{esc(hl)}" href="{esc(url)}" />' for hl, url in alt_links]
        hreflang_tags = "\n" + "\n".join(lines)
    dir_title_meta = ""
    if lang == "ko":
        dir_title_meta = '\n    <meta name="inw-en-directory-title" content="South Korea Smart-Farm, Heat-Pump &amp; Horticultural Grants Guide — 한국어 (KR)">'
    json_ld_str = json.dumps(json_ld_obj, ensure_ascii=False, indent=2)
    return f"""<!DOCTYPE html>
<html lang="{esc(lang)}">
<head>
    <!-- Google tag (gtag.js) -->
    <script async src="https://www.googletagmanager.com/gtag/js?id={GA4_ID}"></script>
    <script>
       {BOT_GUARD_JS}
       window.dataLayer = window.dataLayer || [];
       function gtag(){{dataLayer.push(arguments);}}
       {CONSENT_JS}
       gtag('js', new Date());
       gtag('config', '{GA4_ID}');
    </script>
    <meta charset="UTF-8">
    <meta name="google-adsense-account" content="{ADSENSE_ID}">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <link rel="icon" href="/favicon.ico" sizes="any">
    <link rel="icon" href="/favicon.svg" type="image/svg+xml">
    <link rel="apple-touch-icon" href="/apple-touch-icon.png">
    <title>{esc(title)}</title>
    <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
    <meta name="description" content="{esc(meta_desc)}">
    <meta name="keywords" content="{esc(keywords)}">{dir_title_meta}
    <link rel="canonical" href="{esc(canonical)}" />{hreflang_tags}
    <meta property="og:type" content="website">
    <meta property="og:url" content="{esc(canonical)}">
    <meta property="og:title" content="{esc(title)}">
    <meta property="og:description" content="{esc(meta_desc)}">
    <meta property="og:image" content="https://inwoovation.com/og-cover.jpg">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{esc(title)}">
    <meta name="twitter:description" content="{esc(meta_desc)}">
    <meta name="twitter:image" content="https://inwoovation.com/og-cover.jpg">
    <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={ADSENSE_ID}" crossorigin="anonymous"></script>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@500;700;800&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="../styles.css">
    <link rel="stylesheet" href="../css/global-ui-enhancements.css?v=20261115">
    <script src="../js/global-search-palette.js?v=20261115" defer></script>
{COMMON_STYLE}
    <script type="application/ld+json">
{json_ld_str}
    </script>
</head>"""


def _render_jurisdiction_page(
    spec: dict[str, Any],
    progs: list[dict[str, Any]],
    clim: dict[str, Any],
    peer_specs: list[dict[str, Any]],
    today_iso: str,
) -> str:
    esc = html_lib.escape
    lang = spec["lang"]
    slug = spec["slug"]
    canonical = f"{SITE_ORIGIN}grants/{slug}"
    ccy = spec["currency_code"]
    hdh = int(round(clim["heatingDegreeHours19_5C"]))
    cdh = int(round(clim["coolingDegreeHours25C"]))
    th_mwh = clim["thermalDemandMWhPerHa"]
    lat_mwh = clim["latentRecoverableMWhPerHa"]
    min_dli = clim["winterMinDli"]
    mean_dli = clim["annualMeanDli"]
    t_min = clim["designTempMin99_6C"]
    t_max = clim["designTempMax99_6C"]
    cluster_name = _clean_currency_for_html(clim["name"], lang)

    faqs = _build_faqs(spec, progs, clim)
    alt_links: list[tuple[str, str]] | None = None
    if spec.get("alt_lang"):
        other_lang, other_slug = spec["alt_lang"]
        alt_links = [
            (lang, canonical),
            (other_lang, f"{SITE_ORIGIN}grants/{other_slug}"),
            ("x-default", canonical if lang == "en" else f"{SITE_ORIGIN}grants/{other_slug}"),
        ]

    json_ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebPage",
                "name": spec["h1"],
                "url": canonical,
                "inLanguage": lang,
                "dateModified": today_iso,
                "description": spec["meta_desc"],
                "author": {"@type": "Person", "name": "Inwoo Hwang", "jobTitle": "Horticultural & CEA Systems Engineer"},
                "publisher": {"@type": "Organization", "name": "Inwoovation Lab", "url": SITE_ORIGIN},
            },
            {
                "@type": "Dataset",
                "name": f"{spec['short_label']} Commercial Greenhouse & Agricultural Subsidies Dataset ({len(progs)} Verified Programs)",
                "description": spec["meta_desc"],
                "url": canonical,
                "isAccessibleForFree": True,
                "license": "https://creativecommons.org/licenses/by/4.0/",
                "dateModified": today_iso,
                "creator": {"@type": "Organization", "name": "Inwoovation Lab", "url": SITE_ORIGIN},
                "distribution": [
                    {
                        "@type": "DataDownload",
                        "encodingFormat": "application/json",
                        "contentUrl": "https://inwoovation.com/data/global_agri_subsidies.json",
                    },
                    {
                        "@type": "DataDownload",
                        "encodingFormat": "application/json",
                        "contentUrl": "https://inwoovation.com/data/cluster_climate_subsidy_matrix.json",
                    },
                ],
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Inwoovation Lab", "item": SITE_ORIGIN},
                    {"@type": "ListItem", "position": 2, "name": "Global Greenhouse Grants Hub", "item": f"{SITE_ORIGIN}grants/"},
                    {"@type": "ListItem", "position": 3, "name": spec["short_label"], "item": canonical},
                ],
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a},
                    }
                    for q, a in faqs
                ],
            },
        ],
    }

    head_html = _render_head(
        lang=lang,
        title=spec["title"],
        canonical=canonical,
        meta_desc=spec["meta_desc"],
        keywords=spec["focus_keywords"],
        json_ld_obj=json_ld,
        alt_links=alt_links,
    )

    row_lines = []
    for p in progs:
        pname = esc(_clean_currency_for_html(p.get("name", ""), lang))
        pagency = esc(_clean_currency_for_html(p.get("agency", ""), lang))
        prate = esc(_clean_currency_for_html(p.get("subsidyRate", ""), lang))
        pmax = esc(_clean_currency_for_html(p.get("maxAmount", ""), lang))
        pequip_list = p.get("targetEquipment", [])
        if isinstance(pequip_list, list):
            pequip = ", ".join(_clean_currency_for_html(str(x), lang) for x in pequip_list[:3])
        else:
            pequip = _clean_currency_for_html(str(pequip_list), lang)
        pequip_esc = esc(pequip or "Greenhouse HVAC, Heat Pumps, LEDs & Irrigation")
        purl = esc(str(p.get("officialUrl", "https://inwoovation.com/tools/global-agri-subsidy-grant-navigator.html")))
        pjur = esc(_clean_currency_for_html(p.get("regionName") or p.get("jurisdictionLabel") or spec["country"], lang))
        row_lines.append(
            f"""              <tr>
                <td><strong>{pname}</strong><br><span style="font-size:0.78rem;color:#94a3b8;">{pjur}</span></td>
                <td>{pagency}</td>
                <td><span class="rate-pill">{prate}</span></td>
                <td>{pmax}</td>
                <td>{pequip_esc}</td>
                <td><a href="{purl}" target="_blank" rel="noopener noreferrer" style="color:#38bdf8;font-weight:700;">Official Portal ↗</a></td>
              </tr>"""
        )
    table_rows_html = "\n".join(row_lines)

    if lang == "de":
        intro_p = (
            f"Dieser Fachleitfaden bündelt <strong>{len(progs)} geprüfte Förderprogramme</strong> in <strong>Deutschland (Bund &amp; 16 Bundesländer)</strong> "
            f"für den geschützten Erwerbsgartenbau (Venlo-Gewächshäuser, Wärmepumpen, mehrlagige Energieschirme, LED-Assimilationsbelichtung und geschlossene Bewässerungssysteme) "
            f"und verknüpft sie direkt mit <strong>8.760 Stunden ERA5-Stundenwetterdaten</strong> ({esc(cluster_name)}: {hdh:,} Heizgradstunden, "
            f"{th_mwh:.1f} MWh/ha Jahreswärmebedarf und {lat_mwh:.1f} MWh/ha rückgewinnbare Transpirations-Latentwärme)."
        )
        sec_table_h2 = f"🏛️ Vollständige Fördertabelle ({len(progs)} Bundes- &amp; Länderprogramme)"
        sec_clim_h2 = f"🌡️ Thermodynamische 8.760h-ERA5-Auslegung &amp; DIN V 18599 Bilanz ({esc(cluster_name)})"
        clim_body = (
            f"<p>Im Referenzcluster <strong>{esc(cluster_name)}</strong> erreicht das winterliche Tageslichtintegral (DLI) im Dezember ein Minimum von "
            f"<strong>{min_dli:.2f} mol/m²/d</strong> (Jahresmittel {mean_dli:.2f} mol/m²/d), während die 99,6-%-Auslegungsaußentemperatur auf "
            f"<strong>{t_min:.1f} °C</strong> fällt. Bei einer ungeschirmten Glas-U-Wert-Last steigen die Heizkosten rapide an; der kombinierte Einsatz "
            f"eines doppelten Aluminium-Energieschirms und einer Kondensations-Wärmepumpe (COP 4,4–5,1 bei 42 °C Niedertemperatur-Vorlauf) erschließt "
            f"<strong>{lat_mwh:.1f} MWh/ha/Jahr</strong> an latenter Verdunstungsenthalpie (2.450 kJ/kg Wasserdampf), die sonst über die Firstlüftung verloren ginge.</p>"
            f"<p>Für die Förderfähigkeit im BLE-Bundesprogramm Energieeffizienz ist ein zertifiziertes <strong>Energieberatungskonzept nach DIN V 18599 / EN 13031-1</strong> "
            f"erforderlich, das die spezifische CO₂-Minderung (t CO₂-Äq./Jahr) gegenüber dem fossilen Ist-Zustand bilanziert. Nutzen Sie vor der Antragstellung "
            f"unseren <a href=\"{esc(spec['tool_link'])}\" style=\"color:#34d399;font-weight:700;\">EU-Energieaudit- &amp; BLE-40-%-Amortisationsrechner</a> sowie die "
            f"interaktive Schnellsimulation unten.</p>"
        )
        sim_h2 = f"🧮 Interaktiver Zuschuss- &amp; Wärmepumpen-Amortisationsrechner ({ccy})"
        compliance_h2 = "📋 3-Schritte-Antragsprotokoll (Verbot des vorzeitigen Maßnahmenbeginns)"
        compliance_body = (
            "<ol>"
            "<li><strong>Schritt 1 — Energetische Ist-Aufnahme &amp; Angebotseinholung:</strong> Erfassen Sie den letzten 3-Jahres-Brennstoff- und Stromverbrauch (MWh/a) und holen Sie Vergleichsangebote für Wärmepumpe, Pufferspeicher, Energieschirm oder LED-Belichtung ein — noch <em>ohne</em> Auftragsvergabe.</li>"
            "<li><strong>Schritt 2 — Elektronische Antragstellung (BLE / Länderportal) &amp; Zuwendungsbescheid:</strong> Reichen Sie das Einsparkonzept über das zuständige Fachportal ein und warten Sie zwingend den schriftlichen Zuwendungsbescheid (bzw. die Genehmigung des vorzeitigen Maßnahmenbeginns) ab.</li>"
            "<li><strong>Schritt 3 — Umsetzung, Verwendungsnachweis &amp; Auszahlung:</strong> Nach Inbetriebnahme, Hydraulikabgleich und Vorlage der Schlussrechnungen erfolgt die Auszahlung des nicht rückzahlbaren Investitionszuschusses.</li>"
            "</ol>"
        )
        faq_h2 = "❓ Häufig gestellte Fragen (FAQ) zur Gewächshaus-Förderung"
    elif lang == "ja":
        intro_p = (
            f"本ページは、<strong>日本の施設園芸・スマート農業分野における検証済み{len(progs)}件の補助金・交付金制度</strong>（農林水産省および主要園芸県の支援策）を、"
            f"<strong>年間8,760時間のERA5時間別気象データ</strong>（参照クラスター：{esc(cluster_name)}、暖房度時 {hdh:,} °C·h、年間暖房負荷 {th_mwh:.1f} MWh/ha、"
            f"潜熱回収可能エネルギー {lat_mwh:.1f} MWh/ha）と統合したエンジニアリング・投資採算データベースです。"
        )
        sec_table_h2 = f"🏛️ 日本国内の施設園芸・省エネ・スマート農業補助金一覧（全{len(progs)}制度）"
        sec_clim_h2 = f"🌡️ 8,760時間ERA5微気象解析とヒートポンプ・多層カーテン設計（{esc(cluster_name)}）"
        clim_body = (
            f"<p>参照産地クラスター（<strong>{esc(cluster_name)}</strong>）では、冬季最小日積算光量（DLI）が <strong>{min_dli:.2f} mol/m²/d</strong>（年平均 {mean_dli:.2f} mol/m²/d）、"
            f"冬季99.6%設計外気温が <strong>{t_min:.1f} °C</strong>、夏季設計最高気温が <strong>{t_max:.1f} °C</strong> となります。夜間の高湿度時間帯に天窓換気で除湿を行うと、"
            f"群落蒸散に伴う水蒸気潜熱（2,450 kJ/kg）として年間約 <strong>{lat_mwh:.1f} MWh/ha</strong> の熱エネルギーが屋外へ放出されます。</p>"
            f"<p>農業用ハイブリッドヒートポンプ（低温温水・空調コイルCOP 4.3〜5.0）と多層アルミ保温カーテンを組み合わせ、産地生産基盤パワーアップ事業等の補助（最大 {spec['default_grant_pct']}%）を活用することで、"
            f"A重油・LPGボイラーの燃料費を大幅に圧縮しつつ、飽差（VPD 0.8〜1.2 kPa）の精密制御による灰色かび病抑制と収量向上が同時に実現します。</p>"
        )
        sim_h2 = f"🧮 補助金反映リアルタイム投資回収（ROI・NPV）シミュレーター（{ccy}）"
        compliance_h2 = "📋 補助金採択・交付決定までの実務3ステップ（事前着工禁止ルール）"
        compliance_body = (
            "<ol>"
            "<li><strong>ステップ1 — 省エネ削減効果（燃油削減率15〜30%以上）の定量試算と相見積取得：</strong> 過去3年間のA重油・電力使用実績を整理し、ヒートポンプ・多層カーテン・環境制御盤の導入によるCO₂・燃費削減率を算定します（この段階では発注・契約を行わないでください）。</li>"
            "<li><strong>ステップ2 — 地域協議会・市町村農政課経由の事業計画申請と「交付決定通知」の受領：</strong> 産地生産基盤パワーアップ事業または都道府県単独事業の公募期間内に申請し、正式な交付決定通知書を受領してから発注・施工を開始します。</li>"
            "<li><strong>ステップ3 — 完了検査・実績報告書提出および補助金交付：</strong> 施工写真、検収調書、支払証憑を提出し、確定検査後に補助金が交付されます。</li>"
            "</ol>"
        )
        faq_h2 = "❓ よくある質問（施設園芸・ヒートポンプ補助金 FAQ）"
    elif lang == "ko":
        intro_p = (
            f"본 페이지는 <strong>농림축산식품부·4대 스마트팜 혁신밸리(김제·상주·밀양·고흥)·광역도 및 시·군 농업기술센터의 검증된 시설원예·스마트팜 보조사업 {len(progs)}건</strong>을 "
            f"<strong>연간 8,760시간 ERA5 시간별 기상 레이크하우스 데이터</strong>(기준 권역: {esc(cluster_name)}, 난방도시 {hdh:,} °C·h, 연간 난방부하 {th_mwh:.1f} MWh/ha, "
            f"회수 가능 증산 잠열 {lat_mwh:.1f} MWh/ha)와 직결한 정밀 투자회수(ROI) 분석 허브입니다."
        )
        sec_table_h2 = f"🏛️ 대한민국 시설원예·스마트팜·에너지절감 지원사업 정적 총람 ({len(progs)}개 핵심 트랙)"
        sec_clim_h2 = f"🌡️ 8,760시간 ERA5 미기상 에너지 수지 및 히트펌프·다겹보온 설계 ({esc(cluster_name)})"
        clim_body = (
            f"<p>한국 주요 시설원예 벨트(<strong>{esc(cluster_name)}</strong>)의 동계 최소 일적산광량(DLI)은 <strong>{min_dli:.2f} mol/m²/d</strong>(연평균 {mean_dli:.2f} mol/m²/d), "
            f"동계 99.6% 설계 외기온은 <strong>{t_min:.1f} °C</strong>, 하계 설계 최고기온은 <strong>{t_max:.1f} °C</strong>로 연교차와 야간 다습 부하가 동시에 발생합니다. "
            f"동절기 야간 습도 제어 시 천창 환기에만 의존하면 작물 증산 잠열(2,450 kJ/kg) 손실로 인해 연간 약 <strong>{lat_mwh:.1f} MWh/ha</strong>의 열에너지가 외부로 버려집니다.</p>"
            f"<p>농업에너지이용효율화사업 및 원예시설현대화 지원사업(국비·지방비 보조 + 농신보 저리융자 결합, 기본 시뮬레이션 보조율 {spec['default_grant_pct']}%)을 통해 "
            f"지열·수열·공기열 히트펌프, 축열조(버퍼탱크), 다겹보온커튼 및 양액 순환식 ICT 제어기를 통합 도입하면 면세유 의존도를 구조적으로 낮추고 동계 잿빛곰팡이병을 원천 억제할 수 있습니다.</p>"
        )
        sim_h2 = f"🧮 스마트팜 보조금 반영 실시간 투자회수기간·순현재가치(NPV) 계산기 ({ccy})"
        compliance_h2 = "📋 국고·지방비 보조사업 신청 3단계 필수 규율 (교부결정 전 사전 착공 절대 금지)"
        compliance_body = (
            "<ol>"
            "<li><strong>1단계 — 농업경영체 등록 확인 및 에너지 절감 물량 산출:</strong> 국립농산물품질관리원 농업경영체 등록 정보와 최근 난방유·전력 사용량을 준비하고, 복수 시공업체의 비교견적서 및 설비 사양서(KS·농기계 검정 필증)를 확보합니다(계약·착공 전 단계).</li>"
            "<li><strong>2단계 — 시·군·구 농정과/농업기술센터 공고 접수 및 교부결정 통지 수령:</strong> 매년 1~2월(또는 추가 공모) 사업신청서 접수 후 심의위원회를 거쳐 <strong>보조금 교부결정 통지서</strong>를 공식 수령한 뒤에만 계약·선금 집행·착공을 진행합니다.</li>"
            "<li><strong>3단계 — 준공 검사·보조금 정산(e나라도움/지방보조금관리시스템) 및 사후관리:</strong> 세금계산서·이체확인증·시공 전후 사진을 제출해 정산을 완료하고, 법정 사후관리 기간 동안 목적 외 사용 금지 및 가동 실적을 유지합니다.</li>"
            "</ol>"
        )
        faq_h2 = "❓ 자주 묻는 질문 (스마트팜·시설원예 보조금 FAQ)"
    else:
        intro_p = (
            f"This engineering and statutory capital-budgeting guide indexes <strong>{len(progs)} verified agricultural and commercial greenhouse subsidy programs</strong> "
            f"for <strong>{esc(spec['short_label'])}</strong>, directly coupled with <strong>8,760-hour ERA5 hourly meteorological benchmarks</strong> "
            f"({esc(cluster_name)}: {hdh:,} heating degree-hours, {cdh:,} cooling degree-hours, {th_mwh:.1f} MWh/ha annual heating load, and "
            f"{lat_mwh:.1f} MWh/ha of recoverable canopy latent enthalpy)."
        )
        sec_table_h2 = f"🏛️ Verified Statutory Grants, Utility Rebates &amp; Tax Incentives ({len(progs)} Active Programs)"
        sec_clim_h2 = f"🌡️ Coupled 8,760-Hour ERA5 Psychrometric &amp; HVAC Sizing Benchmark ({esc(cluster_name)})"
        clim_body = (
            f"<p>Across the <strong>{esc(cluster_name)}</strong> horticultural production belt, outdoor Daily Light Integral (DLI) spans an annual mean of "
            f"<strong>{mean_dli:.2f} mol/m²/day</strong> down to a winter solstice trough of <strong>{min_dli:.2f} mol/m²/day</strong>, with 99.6% ASHRAE/EN 13031-1 "
            f"design ambient extremes between <strong>{t_min:.1f} °C</strong> and <strong>{t_max:.1f} °C</strong>. Under screened commercial Venlo or gutter-connected "
            f"polyethylene operation, annual sensible thermal demand averages <strong>{th_mwh:.1f} MWh/ha/year</strong>, while cold-humid boundary-layer hours trap "
            f"<strong>{lat_mwh:.1f} MWh/ha/year</strong> of latent transpiration enthalpy (2,450 kJ/kg of evaporated canopy moisture) that conventional ridge ventilation vents outdoors.</p>"
            f"<p>Pairing mechanical vapor-compression heat pumps (COP 4.2–5.1 on 38–45 °C low-temperature hydronic buffers), dual aluminum thermal/shade screens, and "
            f"DLC-listed ≥3.4 µmol/J LED fixtures with the <strong>{spec['default_grant_pct']}% typical cost-share benchmark</strong> documented above compresses net grower "
            f"equity payback while maintaining optimal generative Vapor Pressure Deficit (0.85–1.25 kPa) and closed-loop fertigation compliance.</p>"
        )
        sim_h2 = f"🧮 Interactive Grant-Adjusted CAPEX Payback &amp; 15-Year NPV Calculator ({ccy})"
        compliance_h2 = "📋 3-Step Statutory Grant Filing &amp; Prior-Approval Protocol"
        compliance_body = (
            "<ol>"
            "<li><strong>Step 1 — Baseline Energy/Water Audit &amp; Vendor Engineering Quotes:</strong> Compile 12–36 months of utility natural gas, fuel oil, propane, or kWh bills alongside itemized equipment quotes specifying seasonal COP, photosynthetic photon efficacy (µmol/J), or screen shading/U-value savings. Do <em>not</em> sign binding purchase orders or pay equipment deposits yet.</li>"
            "<li><strong>Step 2 — Statutory Portal Submission &amp; Written Grant Agreement:</strong> Submit your engineering energy/water audit, farm tax/entity registration, and environmental screening to the administering agency or utility custom-rebate desk. Wait for formal written Notice of Award / Pre-Approval before procurement.</li>"
            "<li><strong>Step 3 — Commissioning, Metered Verification &amp; Grant Reimbursement:</strong> Complete licensed installation, commissioning inspection, and paid-invoice documentation to trigger direct grant disbursement or tax-credit certification.</li>"
            "</ol>"
        )
        faq_h2 = f"❓ Frequently Asked Questions — {esc(spec['short_label'])} Greenhouse Grants"

    alt_banner = ""
    if spec.get("alt_lang"):
        other_lang, other_slug = spec["alt_lang"]
        label_map = {
            "de": "🇩🇪 Auf Deutsch lesen (Deutsche Originalfassung für Gärtnermeister & Betriebe) →",
            "ja": "🇯🇵 日本語版ガイドを読む（農林水産省・都道府県別 施設園芸補助金総覧） →",
            "ko": "🇰🇷 Read Native Korean Statutory Edition — 한국어 (KR) →",
            "en": "🌐 Read English International Edition →",
        }
        alt_banner = (
            f'<div style="margin-top:12px;"><a href="/grants/{esc(other_slug)}" '
            f'style="color:#fbbf24;font-weight:700;text-decoration:none;font-size:0.92rem;">'
            f'{label_map[other_lang]}</a></div>'
        )

    def _peer_display_label(ps: dict[str, Any]) -> str:
        if ps["lang"] == "ko" and lang in ("en", "de"):
            return "South Korea Native Statutory Guide — 한국어 (KR)"
        return ps["short_label"]

    peer_links_html = "\n".join(
        f'          <a href="/grants/{esc(ps["slug"])}">{ps["flag"]} {esc(_peer_display_label(ps))}</a>'
        for ps in peer_specs[:8]
    )

    faq_items_html = "\n".join(
        f"""        <div class="faq-item">
          <h3>{idx}. {esc(q)}</h3>
          <p>{esc(a)}</p>
        </div>"""
        for idx, (q, a) in enumerate(faqs, 1)
    )

    sim_cluster = spec.get("cluster_id") or SIMULATOR_CLUSTER_FALLBACKS.get(spec["country"], "DE-BY-KNOBLAUCHSLAND")
    sim_capex_m2 = int(spec.get("sim_capex_m2", 90))
    sim_area_ha = float(spec.get("sim_area_ha", 2.0))
    sim_deep_params = urlencode({
        "cluster": sim_cluster,
        "grantPct": int(spec["default_grant_pct"]),
        "capex": sim_capex_m2,
        "area": f"{sim_area_ha:.1f}",
    })
    sim_deep_link = f"/tools/regional-climate-subsidy-capex-payback-simulator.html?{sim_deep_params}"

    nav_params: dict[str, str] = {"country": spec.get("nav_country") or spec["country"]}
    if spec.get("nav_query"):
        nav_params["q"] = str(spec["nav_query"])
    if spec.get("nav_category"):
        nav_params["category"] = str(spec["nav_category"])
    nav_deep_link = f"/tools/global-agri-subsidy-grant-navigator.html?{urlencode(nav_params)}"

    walkthrough_html = ""
    if spec.get("walkthrough_sections"):
        wt_title = esc(spec.get("walkthrough_title") or "Statutory Program Engineering Walkthrough")
        wt_blocks = "\n".join(
            f"      <h3>{esc(stitle)}</h3>\n      <p>{esc(sbody)}</p>"
            for stitle, sbody in spec["walkthrough_sections"]
        )
        walkthrough_html = f"""
    <section class="panel-card" style="border-color:rgba(16,185,129,0.38);">
      <h2>{wt_title}</h2>
{wt_blocks}
      <div style="margin-top:14px;">
        <a class="cta-btn" href="{esc(sim_deep_link)}">🧮 Launch Pre-Filled {spec['default_grant_pct']}% Grant × 8,760h ERA5 Scenario →</a>
      </div>
    </section>"""

    return f"""{head_html}
<body>
  <main class="grant-wrap">
    <nav class="grant-breadcrumb" aria-label="Breadcrumb">
      <a href="/">Inwoovation Lab</a> <span>/</span>
      <a href="/grants/">Global Greenhouse Grants Hub (20 Countries)</a> <span>/</span>
      <span>{esc(spec["short_label"])}</span>
    </nav>

    <header class="grant-hero">
      <span class="grant-badge">{spec["flag"]} VERIFIED STATUTORY SUBSIDY &amp; 8,760H ERA5 ROI DOSSIER</span>
      <h1>{esc(spec["h1"])}</h1>
      <p>{intro_p}</p>
      <div>
        <a class="cta-btn" href="{esc(nav_deep_link)}">🔍 Filter All {len(progs)} {esc(spec['country'])} Programs in Interactive Navigator →</a>
        <a class="cta-btn" href="{esc(sim_deep_link)}" style="background:linear-gradient(135deg,#0284c7,#6366f1);">⚡ Open Pre-Filled 8,760h ERA5 Climate × Subsidy Simulator →</a>
      </div>
      {alt_banner}
      <div class="kpi-strip">
        <div class="kpi-box">
          <div class="kpi-val">{len(progs)}</div>
          <div class="kpi-lbl">Verified Grant Programs</div>
        </div>
        <div class="kpi-box">
          <div class="kpi-val">{spec["default_grant_pct"]}%</div>
          <div class="kpi-lbl">Benchmark Cost-Share</div>
        </div>
        <div class="kpi-box">
          <div class="kpi-val">{hdh:,} °C·h</div>
          <div class="kpi-lbl">ERA5 Heating Degree-Hours</div>
        </div>
        <div class="kpi-box">
          <div class="kpi-val">{lat_mwh:.1f} MWh/ha</div>
          <div class="kpi-lbl">Recoverable Latent Heat</div>
        </div>
        <div class="kpi-box">
          <div class="kpi-val">{min_dli:.1f} mol/m²/d</div>
          <div class="kpi-lbl">Winter Min Outdoor DLI</div>
        </div>
      </div>
    </header>
{walkthrough_html}

    <section class="panel-card">
      <h2>{sec_table_h2}</h2>
      <div class="grant-table-wrap">
        <table class="grant-table">
          <thead>
            <tr>
              <th>Program Name &amp; Jurisdiction</th>
              <th>Administering Agency</th>
              <th>Cost-Share / Subsidy Rate</th>
              <th>Statutory Cap / Ceiling</th>
              <th>Eligible CEA / Farm Equipment</th>
              <th>Official Source</th>
            </tr>
          </thead>
          <tbody>
{table_rows_html}
          </tbody>
        </table>
      </div>
      <p style="font-size:0.84rem;color:#94a3b8;margin-top:12px;">Last Statutory Verification: {esc(today_iso)} | Machine-Readable Open Dataset: <a href="/data/global_agri_subsidies.json" style="color:#38bdf8;">global_agri_subsidies.json</a></p>
    </section>

    <!-- INW-LIVE-WIDGET-START -->
    <section class="panel-card" id="grant-roi-widget">
      <h2>{sim_h2}</h2>
      <p style="color:#cbd5e1;font-size:0.94rem;margin-top:0;">Adjust gross project CAPEX, non-repayable grant percentage, annual energy + yield savings, and discount rate (WACC) to model instant capital payback compression in <strong>{esc(ccy)}</strong>:</p>
      <div class="sim-grid">
        <div class="sim-field">
          <label for="inw-capex">Gross Project CAPEX ({esc(ccy)})</label>
          <input id="inw-capex" type="number" min="1000" step="1000" value="{spec['default_capex']}">
        </div>
        <div class="sim-field">
          <label for="inw-grant-pct">Statutory Grant / Rebate Rate (%): <span id="inw-grant-lbl">{spec['default_grant_pct']}%</span></label>
          <input id="inw-grant-pct" type="range" min="0" max="85" step="5" value="{spec['default_grant_pct']}">
        </div>
        <div class="sim-field">
          <label for="inw-ann-save">Annual Energy, CO₂ &amp; Yield Gain ({esc(ccy)}/yr)</label>
          <input id="inw-ann-save" type="number" min="500" step="500" value="{spec['default_savings']}">
        </div>
        <div class="sim-field">
          <label for="inw-wacc">Discount Rate / WACC (%): <span id="inw-wacc-lbl">6.0%</span></label>
          <input id="inw-wacc" type="range" min="2" max="14" step="0.5" value="6.0">
        </div>
      </div>
      <div class="sim-out-grid">
        <div class="sim-out">
          <div class="val" id="out-grant-amt">—</div>
          <div class="lbl">Direct Grant Offset ({esc(ccy)})</div>
        </div>
        <div class="sim-out">
          <div class="val" id="out-net-capex">—</div>
          <div class="lbl">Net Grower Equity ({esc(ccy)})</div>
        </div>
        <div class="sim-out">
          <div class="val" id="out-payback-base">—</div>
          <div class="lbl">Unsubsidized Payback</div>
        </div>
        <div class="sim-out">
          <div class="val" id="out-payback-grant">—</div>
          <div class="lbl">Grant-Adjusted Payback</div>
        </div>
        <div class="sim-out">
          <div class="val" id="out-npv15">—</div>
          <div class="lbl">15-Year Net Present Value</div>
        </div>
      </div>
    </section>
    <!-- INW-LIVE-WIDGET-END -->

    <section class="panel-card">
      <h2>{sec_clim_h2}</h2>
      {clim_body}
    </section>

    <section class="panel-card">
      <h2>{compliance_h2}</h2>
      {compliance_body}
    </section>

    <section class="panel-card">
      <h2>{faq_h2}</h2>
{faq_items_html}
    </section>

    <section class="panel-card">
      <h2>🌍 Explore Other Country &amp; Regional Greenhouse Grant Guides</h2>
      <div class="peer-links">
        <a href="/grants/">🏛️ All 20 Countries Master Subsidy Directory →</a>
{peer_links_html}
      </div>
    </section>

    <!-- INW-TSUKUBA-FUNNEL-START -->
    <section class="panel-card" style="border-color:rgba(16,185,129,0.38);">
      <h2>🔬 Connected Biophysical Calculators, Climate Atlases &amp; Monographs</h2>
      <div class="peer-links">
        <a href="{esc(spec['tool_link'])}">🛠️ Launch Paired Engineering &amp; Subsidy Calculator →</a>
        <a href="/tools/venlocad-3d.html">🏗️ VenloCAD 3D Parametric Glasshouse &amp; EN 13031-1 Engine →</a>
        <a href="{esc(spec['article_link'])}">📚 Read Governing Thermodynamic &amp; CEA Monograph →</a>
        <a href="{esc(spec['climate_link'])}">🌍 Inspect Regional Solar DLI &amp; Psychrometric Climate Guide →</a>
        <a href="/crops/greenhouse-tomato-microclimate-vpd-steering-guide.html">🍅 Commercial High-Wire Tomato VPD &amp; Steering Guide →</a>
        <a href="/directory.html">🗂️ Browse Complete Engineering Portal Directory →</a>
      </div>
    </section>
    <!-- INW-TSUKUBA-FUNNEL-END -->
  </main>

  <footer class="grant-footer">
    <p>© 2026 Inwoovation Lab — Curated by Inwoo Hwang (Horticultural &amp; CEA Systems Engineer) | Last Updated: {esc(today_iso)}</p>
    <p>
      <a href="/about.html">About</a> |
      <a href="/contact.html">Contact</a> |
      <a href="/privacy-policy.html">Privacy Policy</a> |
      <a href="/terms-of-service.html">Terms of Service</a> |
      <a href="/sitemap.xml">Sitemap</a>
    </p>
  </footer>

  <script>
  (function() {{
    var ccy = {json.dumps(ccy)};
    var elCapex = document.getElementById('inw-capex');
    var elPct = document.getElementById('inw-grant-pct');
    var elSave = document.getElementById('inw-ann-save');
    var elWacc = document.getElementById('inw-wacc');
    function fmt(n) {{
      return ccy + ' ' + Math.round(n).toLocaleString('en-US');
    }}
    function recalc() {{
      var capex = Math.max(0, parseFloat(elCapex.value) || 0);
      var pct = Math.min(90, Math.max(0, parseFloat(elPct.value) || 0));
      var save = Math.max(1, parseFloat(elSave.value) || 1);
      var r = (parseFloat(elWacc.value) || 6.0) / 100.0;
      document.getElementById('inw-grant-lbl').textContent = pct.toFixed(0) + '%';
      document.getElementById('inw-wacc-lbl').textContent = (r * 100).toFixed(1) + '%';
      var grantAmt = capex * (pct / 100.0);
      var netCapex = Math.max(0, capex - grantAmt);
      var pbBase = capex / save;
      var pbGrant = netCapex / save;
      var pvSum = 0;
      for (var t = 1; t <= 15; t++) {{
        pvSum += save / Math.pow(1 + r, t);
      }}
      var npv = pvSum - netCapex;
      document.getElementById('out-grant-amt').textContent = fmt(grantAmt);
      document.getElementById('out-net-capex').textContent = fmt(netCapex);
      document.getElementById('out-payback-base').textContent = pbBase.toFixed(1) + ' yrs';
      document.getElementById('out-payback-grant').textContent = pbGrant.toFixed(1) + ' yrs';
      document.getElementById('out-npv15').textContent = (npv >= 0 ? '+' : '') + fmt(npv);
    }}
    [elCapex, elPct, elSave, elWacc].forEach(function(el) {{
      el.addEventListener('input', recalc);
    }});
    recalc();
  }})();
  </script>
</body>
</html>
"""


def _render_hub_index(
    specs_with_counts: list[tuple[dict[str, Any], int, dict[str, Any]]],
    total_programs: int,
    today_iso: str,
) -> str:
    esc = html_lib.escape
    canonical = f"{SITE_ORIGIN}grants/"
    title = f"Global Commercial Greenhouse & CEA Grants Directory (20 Countries · {total_programs} Programs) | Inwoovation"
    meta_desc = (
        f"Static indexable directory of {total_programs} verified commercial greenhouse, heat-pump, LED & irrigation subsidies "
        f"across 20 countries (US, UK, EU, DACH, CA, AU, NZ, JP, KR, AE, SG) coupled with 113,880 hours of ERA5 climate ROI data."
    )
    keywords = (
        "commercial greenhouse grants directory, global agricultural subsidies dataset, USDA REAP CDFA SWEEP, "
        "BLE Gewächshaus Förderung, RVO SDE++ MEI glastuinbouw, DEFRA FETF horticulture, MAFF smart greenhouse subsidy"
    )

    faqs = [
        (
            f"How many verified commercial greenhouse and agricultural grants are indexed in this 20-country hub?",
            f"This directory indexes {total_programs} verified statutory federal, state/provincial/regional, and utility cost-share programs across 20 countries (United States, Germany, United Kingdom, Switzerland, Austria, Netherlands, Belgium, France, Spain, Italy, Denmark, Sweden, Finland, Canada, Australia, New Zealand, Japan, South Korea, United Arab Emirates, and Singapore), organized into {len(specs_with_counts)} dedicated jurisdiction, flagship statutory walkthrough, and native-language engineering guides.",
        ),
        (
            "Can researchers and growers download the underlying machine-readable subsidy and 8,760h ERA5 climate datasets?",
            "Yes. Both primary JSON datasets—global_agri_subsidies.json (260 statutory 7-point grant dossiers) and cluster_climate_subsidy_matrix.json (13 global horticultural clusters × 8,760 hourly ERA5 meteorological records = 113,880 hours)—are openly accessible under CC BY 4.0 and annotated with Schema.org Dataset structured data.",
        ),
        (
            "How are regional heating degree-hours and latent transpiration loads combined with capital cost-share grants?",
            "Each country and regional guide pairs statutory CAPEX subsidy rates (typically 35% to 70%) with local 8,760-hour ERA5 heating degree-hours, winter solstice minimum DLI, and recoverable latent enthalpy (MWh/ha/yr) so growers can calculate both unsubsidized and grant-adjusted discounted payback periods.",
        ),
    ]

    json_ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "CollectionPage",
                "name": f"Global Commercial Greenhouse, Heat-Pump & CEA Subsidies Hub (20 Countries · {total_programs} Programs)",
                "url": canonical,
                "dateModified": today_iso,
                "description": meta_desc,
                "author": {"@type": "Person", "name": "Inwoo Hwang", "jobTitle": "Horticultural & CEA Systems Engineer"},
                "publisher": {"@type": "Organization", "name": "Inwoovation Lab", "url": SITE_ORIGIN},
                "mainEntity": {
                    "@type": "ItemList",
                    "numberOfItems": len(specs_with_counts),
                    "itemListElement": [
                        {
                            "@type": "ListItem",
                            "position": idx,
                            "name": sp["h1"],
                            "url": f"{SITE_ORIGIN}grants/{sp['slug']}",
                        }
                        for idx, (sp, _, _) in enumerate(specs_with_counts, 1)
                    ],
                },
            },
            {
                "@type": "Dataset",
                "name": f"Global Commercial Greenhouse, CEA & Agricultural Subsidies Database (20 Countries · {total_programs} Verified Programs)",
                "description": "Open machine-readable statutory dataset of 260 verified federal, regional/state, and utility agricultural energy, heat-pump, LED lighting, and water-efficiency grants across 20 countries with 7-point filing metadata.",
                "url": canonical,
                "version": "7.2.0-global-20country-ssot",
                "dateModified": today_iso,
                "isAccessibleForFree": True,
                "license": "https://creativecommons.org/licenses/by/4.0/",
                "temporalCoverage": "2025/2027",
                "spatialCoverage": [
                    "United States", "Germany", "United Kingdom", "Switzerland", "Austria",
                    "Netherlands", "Belgium", "France", "Spain", "Italy",
                    "Denmark", "Sweden", "Finland", "Canada", "Australia",
                    "New Zealand", "Japan", "South Korea", "United Arab Emirates", "Singapore",
                ],
                "creator": {"@type": "Organization", "name": "Inwoovation Lab", "url": SITE_ORIGIN},
                "distribution": [
                    {
                        "@type": "DataDownload",
                        "encodingFormat": "application/json",
                        "contentUrl": "https://inwoovation.com/data/global_agri_subsidies.json",
                    }
                ],
            },
            {
                "@type": "Dataset",
                "name": "Global Horticultural Cluster 8,760-Hour ERA5 Climate & Latent Enthalpy Subsidy Matrix (113,880 Hourly Records)",
                "description": "Hourly-integrated 2025 ERA5 agro-climatology benchmark dataset across 13 major commercial greenhouse clusters (113,880 hourly observations) quantifying Heating Degree-Hours, Cooling Degree-Hours, monthly solar DLI, and recoverable latent transpiration enthalpy.",
                "url": "https://inwoovation.com/tools/regional-climate-subsidy-capex-payback-simulator.html",
                "version": "1.0",
                "dateModified": today_iso,
                "isAccessibleForFree": True,
                "license": "https://creativecommons.org/licenses/by/4.0/",
                "temporalCoverage": "2025-01-01/2025-12-31",
                "creator": {"@type": "Organization", "name": "Inwoovation Lab", "url": SITE_ORIGIN},
                "distribution": [
                    {
                        "@type": "DataDownload",
                        "encodingFormat": "application/json",
                        "contentUrl": "https://inwoovation.com/data/cluster_climate_subsidy_matrix.json",
                    }
                ],
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Inwoovation Lab", "item": SITE_ORIGIN},
                    {"@type": "ListItem", "position": 2, "name": "Global Greenhouse Grants Directory", "item": canonical},
                ],
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a},
                    }
                    for q, a in faqs
                ],
            },
        ],
    }

    head_html = _render_head(
        lang="en",
        title=title,
        canonical=canonical,
        meta_desc=meta_desc,
        keywords=keywords,
        json_ld_obj=json_ld,
    )

    cards_html_lines = []
    table_rows_lines = []
    for sp, cnt, clim in specs_with_counts:
        # Keep hub page strictly English/Latin Hangul-free for G6 gate!
        if sp.get("hub_label"):
            label_clean = _clean_currency_for_html(sp["hub_label"], "en")
        elif sp["lang"] == "ko":
            label_clean = "South Korea (Korean Native Edition — MAFRA & Innovation Valleys)"
        elif sp["lang"] == "ja":
            label_clean = "Japan (Japanese Native Edition — MAFF Power-Up & Heat Pumps)"
        elif sp["slug"] == "foerderung-gewaechshaus-waermepumpe-deutschland-ble-bayern.html":
            label_clean = "Germany (German Native Edition — BLE, Bayern, NRW & AFBG)"
        else:
            label_clean = _clean_currency_for_html(sp["short_label"], "en")
        hdh = int(round(clim["heatingDegreeHours19_5C"]))
        lat_mwh = clim["latentRecoverableMWhPerHa"]
        search_tok = f"{label_clean} {sp['country']} {sp['focus_keywords']}".lower()
        search_tok = HANGUL_RE.sub("", search_tok)
        cards_html_lines.append(
            f"""        <a class="peer-card-link" data-search="{esc(search_tok)}" href="/grants/{esc(sp['slug'])}" style="display:block;padding:18px;background:rgba(30,41,59,0.78);border:1px solid rgba(56,189,248,0.24);border-radius:14px;text-decoration:none;color:#f8fafc;">
          <div style="font-size:0.78rem;color:#34d399;font-weight:800;">{sp['flag']} {esc(sp['country'])} · {cnt} VERIFIED GRANTS · {esc(sp['lang'].upper())}</div>
          <div style="font-family:'Outfit',sans-serif;font-size:1.06rem;font-weight:700;margin:6px 0;">{esc(label_clean)}</div>
          <div style="font-size:0.82rem;color:#94a3b8;">Benchmark Grant: <strong>{sp['default_grant_pct']}%</strong> | ERA5 Load: <strong>{hdh:,} °C·h</strong> | Latent Recovery: <strong>{lat_mwh:.1f} MWh/ha</strong></div>
        </a>"""
        )
        table_rows_lines.append(
            f"""            <tr>
              <td><a href="/grants/{esc(sp['slug'])}" style="color:#38bdf8;font-weight:700;text-decoration:none;">{sp['flag']} {esc(label_clean)}</a></td>
              <td>{esc(sp['lang'].upper())}</td>
              <td><strong>{cnt}</strong></td>
              <td><span class="rate-pill">Up to {sp['default_grant_pct']}%</span></td>
              <td>{hdh:,} °C·h</td>
              <td>{lat_mwh:.1f} MWh/ha</td>
              <td>{esc(sp['currency_code'])}</td>
            </tr>"""
        )

    faq_html = "\n".join(
        f"""        <div class="faq-item">
          <h3>{i}. {esc(q)}</h3>
          <p>{esc(a)}</p>
        </div>"""
        for i, (q, a) in enumerate(faqs, 1)
    )

    return f"""{head_html}
<body>
  <main class="grant-wrap">
    <nav class="grant-breadcrumb" aria-label="Breadcrumb">
      <a href="/">Inwoovation Lab</a> <span>/</span>
      <span>Global Greenhouse &amp; CEA Grants Directory (20 Countries)</span>
    </nav>

    <header class="grant-hero">
      <span class="grant-badge">🌍 OPEN STATUTORY DATASET · 20 COUNTRIES · {total_programs} VERIFIED GRANTS · 113,880H ERA5</span>
      <h1>Global Commercial Greenhouse, Heat-Pump &amp; CEA Subsidies Directory (20 Countries &amp; Regional ROI Guides)</h1>
      <p>Select any jurisdiction below to inspect static statutory grant tables, administering agency links, 3-step prior-approval filing rules, and local <strong>8,760-hour ERA5 heating &amp; latent dehumidification payback calculators</strong> across North America, Europe/DACH, Oceania, the Middle East, and East Asia.</p>
      <div>
        <a class="cta-btn" href="/tools/global-agri-subsidy-grant-navigator.html">🔍 Launch Multi-Faceted 260-Grant Navigator →</a>
        <a class="cta-btn" href="/tools/regional-climate-subsidy-capex-payback-simulator.html" style="background:linear-gradient(135deg,#0284c7,#6366f1);">⚡ Launch 13-Cluster 8,760h ERA5 Payback Simulator →</a>
      </div>
      <div class="kpi-strip">
        <div class="kpi-box"><div class="kpi-val">20</div><div class="kpi-lbl">Countries Indexed</div></div>
        <div class="kpi-box"><div class="kpi-val">{total_programs}</div><div class="kpi-lbl">Verified Statutory Grants</div></div>
        <div class="kpi-box"><div class="kpi-val">{len(specs_with_counts)}</div><div class="kpi-lbl">Static Jurisdiction Guides</div></div>
        <div class="kpi-box"><div class="kpi-val">113,880 h</div><div class="kpi-lbl">ERA5 Hourly Weather Records</div></div>
      </div>
    </header>

    <!-- INW-LIVE-WIDGET-START -->
    <section class="panel-card">
      <h2>🔎 Filter {len(specs_with_counts)} Country, State, Native-Language &amp; Flagship Program Subsidy Dossiers</h2>
      <input id="hub-filter" type="search" placeholder="Filter by country, state, statutory program or agency (e.g., USDA REAP, CDFA SWEEP, NYSERDA, BLE 40%, BaySL, SDE++, DEFRA FETF, KliK, Ontario Save on Energy, Victoria VEU, FranceAgriMer, MAFF)..." style="width:100%;box-sizing:border-box;padding:14px 16px;border-radius:12px;border:1px solid rgba(56,189,248,0.4);background:#0f172a;color:#f8fafc;font-size:1rem;margin-bottom:18px;">
      <div id="hub-grid" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(290px,1fr));gap:14px;">
{chr(10).join(cards_html_lines)}
      </div>
    </section>
    <!-- INW-LIVE-WIDGET-END -->

    <section class="panel-card">
      <h2>📊 Comparative Global Cost-Share &amp; ERA5 Thermal Load Matrix</h2>
      <div class="grant-table-wrap">
        <table class="grant-table">
          <thead>
            <tr>
              <th>Jurisdiction / Edition</th>
              <th>Lang</th>
              <th>Verified Grants</th>
              <th>Typical Grant Benchmark</th>
              <th>ERA5 Heating Load</th>
              <th>Recoverable Latent Heat</th>
              <th>Currency</th>
            </tr>
          </thead>
          <tbody>
{chr(10).join(table_rows_lines)}
          </tbody>
        </table>
      </div>
      <p style="font-size:0.86rem;color:#94a3b8;margin-top:14px;">
        <strong>Open Research Datasets (CC BY 4.0):</strong>
        <a href="/data/global_agri_subsidies.json" style="color:#38bdf8;">global_agri_subsidies.json</a> ·
        <a href="/data/cluster_climate_subsidy_matrix.json" style="color:#38bdf8;">cluster_climate_subsidy_matrix.json</a>
      </p>
    </section>

    <section class="panel-card">
      <h2>🔬 Methodology: Coupling Statutory Cost-Share Law with 8,760-Hour Greenhouse Thermodynamics</h2>
      <p>Commercial greenhouse decarbonization investments—such as air-to-water or geothermal heat pumps, Mechanical Vapor Compression (MVC) dehumidification Air Treatment Units (ATUs), double aluminum thermal screens, and high-efficacy horticultural LED interlighting—exhibit vastly different financial payback periods depending on local meteorology, electricity-to-gas price spreads, carbon taxation, and non-repayable government capital grants. Rather than evaluating grants in isolation, every Inwoovation jurisdiction guide couples verified statutory eligibility criteria with hourly ERA5 boundary-layer physics grounded in published engineering standards (DIN V 18599, EN 13031-1, and FAO-56 Penman-Monteith).</p>
      <p>Across high-latitude European and North American glasshouse clusters (such as Nürnberg-Knoblauchsland, Westland, Flanders, Odense, Leamington, and Upstate New York), cold-humid heating hours exceed 4,000 hours per year. Capturing the 2,450 kJ/kg latent heat of canopy transpiration inside a semi-closed hydronic loop cuts primary fossil-fuel consumption by 40% to 62%, while 35% to 70% capital cost-share grants compress grower equity payback into an investable 2.2-to-3.8-year horizon.</p>
    </section>

    <section class="panel-card">
      <h2>❓ Frequently Asked Questions — Global Greenhouse Grants Hub</h2>
{faq_html}
    </section>

    <!-- INW-TSUKUBA-FUNNEL-START -->
    <section class="panel-card" style="border-color:rgba(16,185,129,0.38);">
      <h2>🔬 Connected Biophysical Calculators, Monographs &amp; Crop Atlases</h2>
      <div class="peer-links">
        <a href="/tools/venlocad-3d.html">🏗️ VenloCAD 3D Parametric Glasshouse Architect →</a>
        <a href="/tools/eu-greenhouse-energy-hofnachfolge-roi-simulator.html">🇩🇪 EU DIN V 18599 Energy Audit &amp; BLE 40% Simulator →</a>
        <a href="/articles/article-26-greenhouse-heating-load-din-v-18599.html">📚 Vol. 26: DIN V 18599 Greenhouse Thermal Balance →</a>
        <a href="/articles/article-72-semi-closed-greenhouse-mollier-psychrometrics-latent-heat.html">📚 Vol. 72: Semi-Closed Mollier Psychrometrics →</a>
        <a href="/climate/">🌍 Global 40-Hub Ag-Climate &amp; Solar DLI Atlas →</a>
        <a href="/crops/">🌱 10 Commercial Crop Steering &amp; VPD Atlases →</a>
      </div>
    </section>
    <!-- INW-TSUKUBA-FUNNEL-END -->
  </main>

  <footer class="grant-footer">
    <p>© 2026 Inwoovation Lab — Curated by Inwoo Hwang (Horticultural &amp; CEA Systems Engineer) | Last Updated: {esc(today_iso)}</p>
    <p>
      <a href="/about.html">About</a> |
      <a href="/contact.html">Contact</a> |
      <a href="/privacy-policy.html">Privacy Policy</a> |
      <a href="/terms-of-service.html">Terms of Service</a> |
      <a href="/sitemap.xml">Sitemap</a>
    </p>
  </footer>

  <script>
  (function() {{
    var input = document.getElementById('hub-filter');
    var cards = Array.prototype.slice.call(document.querySelectorAll('.peer-card-link'));
    input.addEventListener('input', function() {{
      var q = input.value.trim().toLowerCase();
      cards.forEach(function(c) {{
        var match = !q || c.getAttribute('data-search').indexOf(q) !== -1;
        c.style.display = match ? 'block' : 'none';
      }});
    }});
  }})();
  </script>
</body>
</html>
"""


def _write_if_changed(path: Path, html: str) -> bool:
    if path.exists():
        old = path.read_text(encoding="utf-8", errors="ignore")
        if old == html:
            return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(html, encoding="utf-8", newline="\n")
    return True


def build() -> int:
    gates_dir = str(HQ_DIR / "Engine" / "Gates")
    if gates_dir not in sys.path:
        sys.path.insert(0, gates_dir)
    import verify_site_integrity as vsi

    subsidies_data = json.loads(SUBSIDIES_JSON.read_text(encoding="utf-8"))
    climate_data = json.loads(CLIMATE_JSON.read_text(encoding="utf-8"))
    all_programs: list[dict[str, Any]] = subsidies_data["programs"]
    total_programs = len(all_programs)
    today_iso = subsidies_data.get("metadata", {}).get("lastVerified", "2026-12-02")
    clusters_by_id = {c["id"]: c for c in climate_data["clusters"]}

    GRANTS_DIR.mkdir(parents=True, exist_ok=True)

    # Pre-create placeholder files if first run so cross-links between /grants/*.html resolve cleanly in H16
    for sp in PAGE_SPECS:
        target_p = GRANTS_DIR / sp["slug"]
        if not target_p.exists():
            target_p.write_text("<!DOCTYPE html><html><head><title>init</title></head><body></body></html>", encoding="utf-8")
    hub_path = GRANTS_DIR / "index.html"
    if not hub_path.exists():
        hub_path.write_text("<!DOCTYPE html><html><head><title>init</title></head><body></body></html>", encoding="utf-8")
    vsi._path_exists.cache_clear()
    vsi._resolve_target.cache_clear()

    specs_with_counts: list[tuple[dict[str, Any], int, dict[str, Any]]] = []
    written = 0

    for idx, sp in enumerate(PAGE_SPECS):
        progs = _select_programs(all_programs, sp)
        if not progs:
            raise RuntimeError(f"Zero programs matched for {sp['slug']}")
        clim = _resolve_climate(clusters_by_id, sp)
        peers = [PAGE_SPECS[(idx + offset) % len(PAGE_SPECS)] for offset in range(1, 9)]
        html = _render_jurisdiction_page(sp, progs, clim, peers, today_iso)
        rel_path = f"grants/{sp['slug']}"
        errs = vsi.validate_single_page_before_write(rel_path, html, portal_dir=str(PORTAL_DIR))
        if errs:
            raise RuntimeError(f"Pokayoke validation failed on {rel_path}: {errs}")
        if _write_if_changed(GRANTS_DIR / sp["slug"], html):
            written += 1
        specs_with_counts.append((sp, len(progs), clim))

    hub_html = _render_hub_index(specs_with_counts, total_programs, today_iso)
    hub_errs = vsi.validate_single_page_before_write("grants/index.html", hub_html, portal_dir=str(PORTAL_DIR))
    if hub_errs:
        raise RuntimeError(f"Pokayoke validation failed on grants/index.html: {hub_errs}")
    if _write_if_changed(hub_path, hub_html):
        written += 1

    print(
        f"  🏛️ [GRANTS SEO HUB] Verified {len(PAGE_SPECS) + 1} static HTML pages in /grants/ "
        f"({written} updated, {total_programs} total programs, 0 H1-H22 errors)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(build())
