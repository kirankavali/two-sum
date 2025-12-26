def twosum(nums, target):
    d = {}

    for i in range(len(nums)):
        diff = target - nums[i]
        if diff in d:
            return [d[diff], i]
        else:
            d[nums[i]] = i

    return []
