"""Combined regional catalog for East and Northeast India."""
from seed_catalog.east_india import EAST_CITIES
from seed_catalog.northeast_1 import NORTHEAST_PART1_CITIES
from seed_catalog.northeast_2 import NORTHEAST_PART2_CITIES

EAST_NORTHEAST_CITIES = EAST_CITIES + NORTHEAST_PART1_CITIES + NORTHEAST_PART2_CITIES
