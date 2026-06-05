# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   ft_plant_age.py                                     :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: dcoelho <dcoelho@student.42porto.com>       +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/06/04 16:08:21 by dcoelho            #+#    #+#             #
#   Updated: 2026/06/04 16:16:30 by dcoelho           ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

def ft_plant_age():
    age = int(input("Enter plant age in days: "))
    if age > 60:
        print("Plant is ready to harvest!")
    else:
        print("Plant needs more time to grow.")
