# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_count_harvest_recursive.py                       :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: dcoelho <dcoelho@student.42porto.com>       +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/06/04 16:35:08 by dcoelho            #+#    #+#             #
#   Updated: 2026/06/04 17:00:12 by dcoelho           ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

def ft_count_harvest_recursive():
    days = int(input("Days until harvest: "))

    def day_count(day) -> int:
        if day > 1:
            day_count(day - 1)
        print(f"Day {day}")
    day_count(days)
    print("Harvest time!")
