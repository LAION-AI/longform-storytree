"""Orthogonal Diversity Matrix for generating 10-50+ non-collapsing series seeds."""

from __future__ import annotations

import hashlib
import json
from dataclasses import asdict, dataclass
from typing import Any

GENRE_TRADITIONS = [
    ("dark_feudal_political", "Adult dark feudal-political drama with grounded low magic — refuses chosen-one power fantasies"),
    ("maritime_institutional_noir", "Maritime port-authority institutional noir — refuses lone-wolf vigilante catharsis"),
    ("alpine_border_thriller", "Alpine customs-and-medical border thriller — refuses super-spy omnipotence"),
    ("orbital_logistics_drama", "Hard-science orbital freight and union drama — refuses space-opera chosen-bloodline empires"),
    ("archival_coldwar_espionage", "Mid-century diplomatic and archival espionage drama — refuses glamorous action-heroics"),
    ("hydraulic_desert_mystery", "Arid watershed-politics and civil-engineering mystery — refuses orientalist mysticism"),
    ("industrial_family_tragedy", "Post-industrial shipping-town generational tragedy — refuses sentimental redemption arcs"),
    ("renaissance_guild_intrigue", "Early-modern printing-guild and banking conspiracy drama — refuses cartoon Borgia villainy"),
    ("subarctic_research_thriller", "Polar weather-station epistemic survival thriller — refuses monster-of-the-week slasher tropes"),
    ("rail_frontier_ensemble", "19th-century mountain-railway labor and surveying ensemble drama — refuses mythic cowboy nostalgia"),
]

CULTURAL_PHONETIC_ROOTS = [
    ("germanic_alpine", "Germanic/Alpine occupational names (e.g., Riemer, Brenner, Hafner, Sattler, Gruber)"),
    ("north_sea_maritime", "Dutch/Frisian/North-Sea coastal names (e.g., Vermeer, Bakker, Dijk, Lindeman, Koster)"),
    ("adriatic_venetian", "Northern Italian/Dalmatian mercantile names (e.g., Bellini, Kovac, Marchetti, Novak, Ferri)"),
    ("levantine_maghrebi", "Grounded Levantine/Andalusian/Maghrebi phonology (e.g., Nadira, Tariq, Haddad, Mansour, Salma)"),
    ("baltic_nordic", "Baltic/Finnic/Scandinavian plain-spoken names (e.g., Koskinen, Lindholm, Tamm, Nyman, Halvorsen)"),
    ("iberian_atlantic", "Galician/Portuguese/Castilian coastal names (e.g., Ferreira, Duarte, Mendoza, Castro, Peixoto)"),
    ("central_slavic", "Bohemian/Polish/Carpathian grounded names (e.g., Dvorak, Kowalski, Marek, Horak, Zelenka)"),
    ("east_asian_port", "Grounded Korean/Japanese/Taiwanese realistic contemporary or historical names (e.g., Han, Sato, Lin, Park, Takahashi)"),
    ("scottish_irish_industrial", "Clyde/Ulster/Northumbrian working-class names (e.g., Callaghan, MacLeod, Baird, Gallagher, Reid)"),
    ("west_african_coastal", "Grounded Ghanaian/Senegalese/Nigerian mercantile names (e.g., Mensah, Diallo, Okafor, Boateng, Ndiaye)"),
]

FUNDAMENTAL_HUMAN_DILEMMAS = [
    ("painless_relief_vs_earned_meaning", "Immediate material or emotional relief that numbs memory and agency vs. painful, earned human tenderness"),
    ("family_loyalty_vs_civic_truth", "Protecting one's own household at any moral cost vs. telling a public truth that destroys kin"),
    ("institutional_order_vs_conscience", "Preserving an imperfect stabilizing institution vs. exposing its buried foundational crime"),
    ("mercy_vs_deterrence", "Breaking a cycle of retaliation at personal vulnerability vs. answering cruelty with force so predators stop"),
    ("parental_protection_vs_autonomy", "Choosing safety and status for someone you love against their will vs. letting them risk ruin on their own terms"),
    ("belonging_vs_self_authorship", "Remaining loyal to a tight-knit community's unspoken code vs. leaving to become who you truly are"),
    ("debt_forgiveness_vs_accountability", "Canceling crushing historical debts to let the living breathe vs. honoring strict contracts that sustain trust"),
    ("truth_vs_bearable_illusion", "Exposing a shattering truth to people who built their lives on a stabilizing lie vs. bearing the lie alone"),
]

AUDIENCE_COHORTS = [
    ("prestige_institutional_and_family", "Prestige political-drama viewers (The Wire / Succession / Andor) + character-driven family drama audiences"),
    ("epistemic_puzzle_and_literary", "Epistemic mystery readers + demanding literary-fiction audiences who prize unreliable perspectives"),
    ("grounded_worldbuilding_and_moral", "Classic low-magic/historical worldbuilding fans + philosophically curious drama viewers"),
    ("workplace_craft_and_thriller", "Technical/procedural craft enthusiasts (Chernobyl / Margin Call) + high-tension slow-burn thriller viewers"),
]

SERIALIZATION_PROFILES = [
    ("serialized_high_cliffhanger", "serialized", "high — 75% split-event or reframing cliffhangers, immediate pickup"),
    ("hybrid_case_plus_arc", "hybrid", "moderate — each episode settles a local operational crisis while advancing a hidden season vise"),
    ("pod_serialized_movements", "serialized", "pod — 2-3 episode mini-movements culminating in structural reversals"),
]


@dataclass
class SeriesSeed:
    index: int
    series_slug: str
    medium: str
    episodes: int
    genre_key: str
    genre_brief: str
    cultural_key: str
    cultural_guidance_harness_only: str
    dilemma_key: str
    dilemma_brief: str
    audience_key: str
    audience_brief: str
    serialization_key: str
    serialization_mode: str
    cliffhanger_guidance: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def generate_fleet_seeds(
    count: int,
    *,
    medium: str = "screenplay_hbo",
    episodes: int = 8,
    salt: str = "laion-storytree-v1",
) -> list[SeriesSeed]:
    """Generate `count` maximally orthogonal series seeds using coprime strides."""
    seeds: list[SeriesSeed] = []
    # Coprime strides across table sizes ensure minimal pair overlap up to 50+ series
    for i in range(count):
        g = GENRE_TRADITIONS[(i * 1) % len(GENRE_TRADITIONS)]
        c = CULTURAL_PHONETIC_ROOTS[(i * 3 + 1) % len(CULTURAL_PHONETIC_ROOTS)]
        d = FUNDAMENTAL_HUMAN_DILEMMAS[(i * 5 + 2) % len(FUNDAMENTAL_HUMAN_DILEMMAS)]
        a = AUDIENCE_COHORTS[(i * 1 + (i // len(GENRE_TRADITIONS))) % len(AUDIENCE_COHORTS)]
        s = SERIALIZATION_PROFILES[(i * 2 + (i // 7)) % len(SERIALIZATION_PROFILES)]
        digest = hashlib.sha256(f"{salt}:{i}:{g[0]}:{c[0]}:{d[0]}".encode()).hexdigest()[:6]
        slug = f"s{i+1:02d}_{g[0].split('_')[0]}_{c[0].split('_')[0]}_{digest}"
        seeds.append(
            SeriesSeed(
                index=i + 1,
                series_slug=slug,
                medium=medium,
                episodes=episodes,
                genre_key=g[0],
                genre_brief=g[1],
                cultural_key=c[0],
                cultural_guidance_harness_only=c[1],
                dilemma_key=d[0],
                dilemma_brief=d[1],
                audience_key=a[0],
                audience_brief=a[1],
                serialization_key=s[0],
                serialization_mode=s[1],
                cliffhanger_guidance=s[2],
            )
        )
    return seeds


if __name__ == "__main__":
    plan = [s.to_dict() for s in generate_fleet_seeds(10)]
    print(json.dumps(plan, indent=2))
