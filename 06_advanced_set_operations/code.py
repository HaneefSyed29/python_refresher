friends = {"haneef", "sufiyan", "fazal", "sumit"}
abroad = {"haneef", "fazal"}

local_friends = friends.difference(abroad)
print(local_friends)

local = {"sumit"}
abroad = {"haneef", "sufiyan"}

total_friends = local.union(abroad)
print(total_friends)

art = {"Bob", "Jen", "Rolf", "Charlie"}
science = {"Bob", "Jen", "Adam", "Anne"}

both = art.intersection(science)
print(both)

