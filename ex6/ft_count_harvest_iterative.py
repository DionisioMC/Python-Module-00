# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_count_harvest_iterative.py                       :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: dcoelho <dcoelho@student.42porto.com>       +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/06/04 16:25:50 by dcoelho            #+#    #+#             #
#   Updated: 2026/06/04 16:48:39 by dcoelho           ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

def ft_count_harvest_iterative() -> None:
    days = int(input("Days until harvest: "))
    for i in range(1, (days + 1)):
        print(f"Day {i}")
    print("Harvest time!")
