from collections import Counter
import os

os.system("clear")

waypoint_journey = "robovrbrrorbybvborbybobrrbyoryyorbboyrybyyryvbyvoryyboyrbrvoobyrbroryoyobvvyooybbyvorvryvroororoooobbyvyryvboryyvbyvvorrbbryobooovvvyrvbobryyvbrobrrybbryrovbvoorooyrrborbrobrrbyvrryyrooborvrvrvrrrbryroybbrybyorbvyrrrybybrroyborryoyrboobbyybbyyvooryrrbvvborybyrororovyvvroyboybvovovvbrvvvoybbrrryoryrbyrbroboyorboyvvyrvbrvyrorryoovyrbrrobrrooobybbbbbbyoyorryrrovbyybbbyroobbyryroorvbvrrbboyyyrvbobybvybyyrrorbyyyyboyyybvryvoobvybovobrrrovbovrvoyrvvbyobbyorbbrybbyryyvovobororyrvyrrroyyvbyyorrrrrbyyryyoovvrrovobovoyyrobboyobybvryybyybyrbovooyyvrrrbrrybooybrvyyoryyoroyybvyvorvvbyyoyvovbbyrvbovrbyvoyrvbvvooyoryyrrbbbyobovrvvyoyrrbyyrvvbybvyobovbyyvorobrybbrorrbbbrvorvoyyybryrrrrbrobyyyrbbryvvobbbvybvvbrrbbrrrorrvyrbbrrbrrrbvbvbrbbbyvrorvoyovroyyryyvbbyybvoyybbyrobyobrbvbyybyyryrvbyrbrbrbyorybyyorryybrrbrbvyyvbbvyybvyoobyrvbovborbbyoybrrvyyvbyvrborvrbbbryvyryyoyvrvyrvyyrrybrorovovbvvvobooyvrvbyyoyrybrrobbvybvvvbryobboyrbrbyoyvvvboybrbrbbobybyyrbroyvbyvovrvbvbooovovbryobovrrryoryrybrybbvrvyrbvybrbrobobbyovrbbrrbbbryyorrbbvbyyorvvrrbbbborbovvrovvorooorro"

waypoint_order = "roygbv"
waypoint_indexes = []
waypoint_distances = []

print(f"There are {len(waypoint_journey)} waypoints in total.")
print(f"The last character is {waypoint_journey[len(waypoint_journey)-1]}")

for character in waypoint_journey:
    waypoint_indexes.append(waypoint_order.index(character))

print(f"Here is the index array: {waypoint_indexes}")

print(f"There are {len(waypoint_indexes)} in the indexes array.")

for item in range(1, len(waypoint_indexes)):
    wp_to = waypoint_indexes[item]
    wp_from = waypoint_indexes[item -1]
    wp_distance = int(wp_to) - int(wp_from)
    if wp_distance < 1:
        wp_distance += 6
    waypoint_distances.append(wp_distance)

print(f"There are {len(waypoint_distances)} items in the distance array")

print(f"Here is the list of distances: {waypoint_distances}")

total_distance = sum(waypoint_distances)

print(f"The total distance is {total_distance}")
print("======================")
print("Part Two")
print("======================")

test = waypoint_journey
cnt = Counter(test)
print(f"New journey {test}")
new_arrangement = []
new_sort_order = "rvbgyo"
for char in new_sort_order:
    for i in range(cnt[char]):
        new_arrangement.append(char)
print(new_arrangement)

waypoint_indexes = []
waypoint_distances = []

print(f"There are {len(new_arrangement)} waypoints in total.")
print(f"The last character is {new_arrangement[len(new_arrangement)-1]}")

for character in new_arrangement:
    waypoint_indexes.append(waypoint_order.index(character))

print(f"Here is the index array: {waypoint_indexes}")

print(f"There are {len(waypoint_indexes)} in the indexes array.")

for item in range(1, len(waypoint_indexes)):
    wp_to = waypoint_indexes[item]
    wp_from = waypoint_indexes[item -1]
    wp_distance = int(wp_to) - int(wp_from)
    if wp_distance < 1:
        wp_distance += 6
    waypoint_distances.append(wp_distance)

print(f"There are {len(waypoint_distances)} items in the distance array")

print(f"Here is the list of distances: {waypoint_distances}")

total_distance = sum(waypoint_distances)

print(f"The total distance is {total_distance}")
