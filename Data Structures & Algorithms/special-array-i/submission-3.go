func isArraySpecial(nums []int) bool {
    for i := range len(nums) - 1 {
		if nums[i] % 2 == nums[i + 1] % 2 {
			return false
		}
	}
	return true
}