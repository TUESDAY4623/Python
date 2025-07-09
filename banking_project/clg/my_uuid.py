import uuid

# Random UUID (jo humne use kiya)
random_uuid = uuid.uuid4()
print(random_uuid)  # Example: 123e4567-e89b-12d3-a456-426614174000

# First 8 characters (jo humne account number ke liye use kiye)
short_uuid = str(random_uuid)[:8]
print(short_uuid)  # Example: 123e4567

# Timestamp based UUID
time_uuid = uuid.uuid1()
print(time_uuid)  # Example: 2d7fc7f0-7706-11ee-b962-0242ac120002

# MD5 hash based UUID
namespace = uuid.NAMESPACE_DNS
name = "example.com"
md5_uuid = uuid.uuid3(namespace, name)
print(md5_uuid)  # Example: 9073926b-929f-31c2-abc9-fad77ae3e8eb

# SHA-1 hash based UUID
sha1_uuid = uuid.uuid5(namespace, name)
print(sha1_uuid)  # Example: 5df41881-3aed-3515-88a7-2f4a814cf09e
