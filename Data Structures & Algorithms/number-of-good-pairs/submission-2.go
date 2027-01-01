func numIdenticalPairs(nums []int) int {
	
	freq := make(map[int]int)

	for _, num := range nums {
		freq[num] ++
	}

	result := 0

	for _, count := range freq {
		result += count * (count - 1) / 2
	}

	return result
}