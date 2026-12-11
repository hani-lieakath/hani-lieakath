names = []
i = 1

print("Enter five event names:")
while i <= 5:
    name = input(f"{i}. ")
    names.append(name)
    i = i + 1

events = tuple(names)
print("\nRegistered events:", events)
print("First event:", events[0])
print("Last event:", events[-1])
print("First three events:", events[:3])
print("Total number of events:", len(events))

search = input("\nEnter an event name to search: ")
if search in events:
    print(f"{search} is available")
    print(f"Position of {search} is {events.index(search)}")
else:
    print(f"{search} is not available")

print(f"Number of times {search} appears: {events.count(search)}")

event_list = list(events)
new_event = input("\nEnter a new event to add: ")
event_list.append(new_event)
print("Updated list:", event_list)

events = tuple(event_list)
print("Final event list:", events)