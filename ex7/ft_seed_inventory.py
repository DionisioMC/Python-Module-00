# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_seed_inventory.py                                :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: dcoelho <dcoelho@student.42porto.com>       +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/06/04 17:01:11 by dcoelho            #+#    #+#             #
#   Updated: 2026/06/05 12:00:02 by dcoelho           ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    seed_type = seed_type.capitalize()
    packets = f"{seed_type} seeds: {quantity} {unit} available"
    grams = f"{seed_type} seeds: {quantity} {unit} total"
    area = f"{seed_type} seeds: covers {quantity} square meters"
    if unit.lower() == "packets":
        print(packets)
    elif unit.lower() == "grams":
        print(grams)
    elif unit.lower() == "area":
        print(area)
    else:
        print("Unknown unit type")
