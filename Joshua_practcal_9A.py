def linear_probing_insert(hash_size, data):
    hash_table = [None] * hash_size
    for value in data:
        hash_index = value % hash_size
        original_index = hash_index
        while hash_table[hash_index] is not None:
            hash_index = (hash_index + 1) % hash_size
            if hash_index == original_index:
                print(f"Hash table is full! Couldn't insert {value}")
                break
        if hash_table[hash_index] is None:
            hash_table[hash_index] = value
    return hash_table

def update_value(hash_table, old_value, new_value):
    hash_size = len(hash_table)
    hash_index = old_value % hash_size
    original_index = hash_index
    while hash_table[hash_index] is not None:
        if hash_table[hash_index] == old_value:
            hash_table[hash_index] = new_value
            print(f"Successfully updated {old_value} to {new_value} at index {hash_index}.")
            return hash_table
        hash_index = (hash_index + 1) % hash_size
        if hash_index == original_index:
            break
    print(f"Value {old_value} not found in the hash table.")
    return hash_table

if __name__ == "__main__":
    hash_size = int(input("Enter size of hash table: "))
    data_input = input("Enter data (space-separated numbers): ")
    data = list(map(int, data_input.split()))

    final_table = linear_probing_insert(hash_size, data)

    print("\nInitial Hash Table:")
    for i, v in enumerate(final_table):
        print(f"Index {i}: {v}")

    old_val = int(input("\nEnter the value you want to change: "))
    new_val = int(input("Enter the new value: "))

    final_table = update_value(final_table, old_val, new_val)

    print("\nUpdated Hash Table:")
    for i, v in enumerate(final_table):
        print(f"Index {i}: {v}")
