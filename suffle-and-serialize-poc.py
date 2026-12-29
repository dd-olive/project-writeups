#!/usr/bin/env python3
# This is a proof-of-concept for shuffling and serializing entries into a ringbuffer and multiple queues. It was originally three files, but for the sake of having a simple table of contents, I have put all three original files here.


import random


def accept_entry(entry: str) -> bool:
    return add_to_ringbuffer(entry)

def accept_entries(entries: list[str]) -> bool:
    result = True
    successes = 0
    total = len(entries)
    for entry in entries:
        if accept_entry(entry):
            successes += 1
        else:
            result = False
    print(f"Successfully added {successes}/{total} entries.")
    return result

ringbuffer = [""] * 731
iteration_pos = random.randint(0, 100)
iteration = 0
spiral = 213  # make sure this is relatively prime to the length of the ringbuffer, see __main__ if statement for easy generation
def add_to_ringbuffer(entry: str) -> bool:
    # This ensures that the entry is added to a pseudo-random position in the ringbuffer
    global iteration, spiral, iteration_pos
    ringbuffer[iteration_pos*spiral % len(ringbuffer)] = entry
    iteration += 1
    iteration_pos += 1
    if iteration >= len(ringbuffer):
        return False
    return True


def output_entries(entries: list[str]) -> tuple[list[str], int]:
    out_list = [""]*len(entries)
    i = 0
    for entry in entries:
        if entry:
            out_list[i] = entry
            i += 1
    return out_list, i

if __name__ == "__main__":
    # import random, math
    # a, b = random.randint(2, 1000), random.randint(2, 1000)
    # while math.gcd(a, b) != 1:
    #     a, b = random.randint(2, 1000), random.randint(2, 1000)
    # print(a, b)
    accept_entries([str(i) for i in range(50)])
    res, count = output_entries(ringbuffer)
    print(count)
    print(res[0:count])

   # -----

import random, copy

def shuffle(*mapped: list[str]) -> list[str]:
    shuffled_queues = [queue[:] for queue in mapped]
    for queue in shuffled_queues:
        random.shuffle(queue)
    

    # In this implementation, it each entry has an equal chance at being the next entry selected, regardless of initial queue lengths.

    serialized = [None]*sum(len(queue) for queue in mapped)
    queue_indices = [0] * len(shuffled_queues)
    queues_list = [x for x in range(len(shuffled_queues))]
    
    i = 0
    max_len = max(len(queue) for queue in shuffled_queues)
    while len(queues_list) > 0 and i < len(serialized):
        q_idx = random.choice(queues_list)
        if queue_indices[q_idx] < len(shuffled_queues[q_idx]):
            # Decide whether to skip this entry to ensure equal chance for all entries
            if (random.randint(0, max_len-1) >= len(shuffled_queues[q_idx]) - queue_indices[q_idx]):
                continue
            serialized[i] = shuffled_queues[q_idx][queue_indices[q_idx]]
            queue_indices[q_idx] += 1
            i += 1
            max_len = max(len(queue)-queue_indices[idx] for idx, queue in enumerate(shuffled_queues))


    return serialized
    

if __name__ == "__main__":
    entries1 = ["1" for i in range(50)]
    entries2 = ["2" for i in range(50)]
    entries3 = ["3" for i in range(50)]

    result = shuffle(entries1, entries2, entries3)

    print(len(result))
    print("".join(result))

#----

import random, copy

def shuffle(*mapped: list[str]) -> list[str]:
    shuffled_queues = [queue[:] for queue in mapped]
    for queue in shuffled_queues:
        random.shuffle(queue)
    

    # In this implementation, it is advantageous to get into a shorter queue.

    serialized = [None]*sum(len(queue) for queue in mapped)
    queue_indices = [0] * len(shuffled_queues)
    queues_list = [x for x in range(len(shuffled_queues))]
    
    i = 0
    while len(queues_list) > 0 and i < len(serialized):
        q_idx = random.choice(queues_list)
        if queue_indices[q_idx] < len(shuffled_queues[q_idx]):
            serialized[i] = shuffled_queues[q_idx][queue_indices[q_idx]]
            queue_indices[q_idx] += 1
            i += 1
        else:
            queues_list.remove(q_idx)
    
    return serialized
    

if __name__ == "__main__":
    entries1 = ["1" for i in range(50)]
    entries2 = ["2" for i in range(50)]
    entries3 = ["3" for i in range(50)]

    result = shuffle(entries1, entries2, entries3)

    print(len(result))
    print("".join(result))

