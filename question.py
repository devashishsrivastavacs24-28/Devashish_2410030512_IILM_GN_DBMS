# 1.The code that prints the sum of the values from 1 to 3 using the print() function is print(1+2+3). With reference to this 
# code, print the sum of the values from 1 to 5 as follows.

solution = print(1 + 2 + 3 + 4 + 5)

# 2a.The figure below is a flowchart of a program that finds the sum of odd numbers among integers between 1 and 100 and 
# prints the sum. Fill in the blanks in the second figure of the following flowchart.

solution = sum = 0
i = 1

while i <= 100:
    if i % 2 != 0:
        sum = sum + i
    i = i + 1

print(sum)

# 2b.Quiz
# We will write a program that receives a positive integer from the user and tells whether it is an odd or even number. 
# Complete the appropriate pseudo code for the underlined part.

solution = n = int(input("Enter a positive integer: "))

if n % 2 == 0:
    print("Even number")
else:
    print("Odd number")


# 3.
# Write a code to print the following decorative output. In the first line, use only one '*' character with the operator * and 
# number. In the second line, use only one '#' character and one space with the operator * and number.
# Coding guideline: In the case of the first line, print in the same way as '*' * number n. The second line also uses the *
 
solution = n = int(input())

print('*' * n)
print('# ' * n)


# 4.Write and save the following name and address in the name and address variables, respectively. Write a code that 
# prints them to the screen.

solution = name = "Devashish Srivastava"
address = "Kasna, Greater Noida, Uttar Pradesh, India"

print(name)
print(address)

# 5. Expect the output of the following code and write it down.

solution =  x = 1
y = 0

print(x and y)
print(x or y)
print(not x)
print(not y)

# 6.Write a program that takes two random integers as input and lists them from smallest to largest.
# (Condition: Two integers are not the same number.)
# Coding guideline: Receive the user's input with the input function and convert it to an integer using the int function. 
# Next, use an if statement to compare and print the two values.

Solution = a = int(input())
b = int(input())

if a < b:
    print(a, b)
else:
    print(b, a)

#  7. Write a program that performs the following using a compound conditional expression of an if statement.
# Coding guideline: Write a code that performs differently depending on whether the answer to the first question is 0 or 1, 
# as shown below.

solution = adult = int(input("Are you an adult? (1 if you are an adult, 0 if you are minor): "))
married = int(input("Are you married? (1 if you are married, 0 if you are single): "))

if adult == 1 and married == 1:
    print("You are an adult who is married.")
elif adult == 1 and married == 0:
    print("You are an adult who is single.")
elif adult == 0 and married == 1:
    print("You are a minor who is married.")
else:
    print("You are a minor who is single.")

# 8.Among the positive natural numbers other than 1, a number that is not prime is called a composite number. Print the 
# prime and composite numbers from 2 to 12 as follows.
# Coding guideline: Use the for statement to solve this problem. When using a nested for statement, an expression for 
# determining a prime number must be entered in the inner for statement.

solution = for num in range(2, 13):
is_prime = True

for i in range(2, num):
 if num % i == 0:
            is_prime = False
            break

 if is_prime:
    print(num, ": Prime number")
 else:
        print(num, ": Composite number")

# 9. An Armstrong number is a three-digit integer that is equal to the sum of the cubes of each digit. Find all Armstrong 
# numbers among three-digit integers and print them as follows.
# Coding guideline: All numbers from 100 to 999 should be searched using the for statement.
solution = print("Three-digit Armstrong numbers:", end=" ")

for num in range(100, 1000):
    a = num // 100
    b = (num // 10) % 10
    c = num % 10

    if num == a**3 + b**3 + c**3:
        print(num, end=" ")

# 10.If there are two lists l1 and l2 with the following strings, use the combination of l1 and l2 to print as follows. Coding guideline: Use nested loops to print it out
solution = l1 = ['I like', 'I love']
l2 = ['pancake.', 'kiwi juice.', 'espresso.']

for x in l1:
    for y in l2:
        print(x, y)

# 11.The person dictionary is defined as follows. Add a new item to this person dictionary with the key 'Father' and the value 
# 'John Doe'. And then print the person dictionary.
# Coding guideline: After defining the person dictionary, write a code to add new items.

solution = person = {
    'Name': 'David Doe',
    'Age': 26,
    'Weight': 82,
    'Job': 'Data scientist'
}

person['Father'] = 'John Doe'

print(person)

# 12.With tuple data, the values of two variables can be swapped without using a temporary variable. Using this swapping 
# method, write a program that moves the largest value in the given list to the last.
# Coding guideline: Use a for loop. When swapping values in a list, additional variables such as temp should not be used.

solution = lst = [5, 6, 3, 9, 2, 12, 3, 8, 7]

for i in range(len(lst) - 1):
    if lst[i] > lst[i + 1]:
        lst[i], lst[i + 1] = lst[i + 1], lst[i]

print(lst)

# 13.The two-dimensional array a contains the values [[1, 2], [3, 4], [5, 6]]. Change this two-dimensional array to a onedimensional array like [1, 2, 3, 4, 5, 6], and print it out.
# Coding guideline: Use a for loop. Define a new array and put the elements of a into this array.

solution = a = [[1, 2], [3, 4], [5, 6]]
b = []

for row in a:
    for value in row:
        b.append(value)

print(b)

# 14.There is a dictionary variable maria as follows. In this dictionary variable, courses such as ‘korean' and ‘english' and their 
# scores are stored as key:value. Print the average score of 89.25 for maria's subject scores.
# Coding guideline: Use a dictionary method such as values() and len() function.

solution = maria = {
    'korean': 92,
    'english': 85,
    'math': 88,
    'science': 92
}

avg = sum(maria.values()) / len(maria)

print(avg)

# 15.Declare a nested dictionary school as follows. Next, use the deepcopy() function of the copy module to write a program 
# that 'copy' to another variable, school2. (Check that school and school2 are different variables through the is operator.) 
# Coding guideline: Print so that the result of school is school2 is false.
solution = import copy

school = {
    'kim': {'age': 16, 'hei': 170, 'grade': 3},
    'lee': {'age': 15, 'hei': 168, 'grade': 2},
    'choi': {'age': 14, 'hei': 173, 'grade': 1}
}

school2 = copy.deepcopy(school)

print(school is school2)

# 16.There is a scores tuple as follows. This tuple contains information about four students, including each student's name 
# and English, math, and science grades. For example, ‘Hyun’ has an English score of 88, a math score of 95, and a science 
# score of 90. Extract only math scores by unpacking the scores tuple. Write a code that calculates the average of these 
# extracted math scores.
# Coding guideline: Use the zip function to solve the problem

solution = scores = (
    ('Hyun', 88, 95, 90),
    ('Kang', 85, 90, 95),
    ('Park', 70, 90, 80),
    ('Hong', 90, 90, 95)
)

_, _, math_scores, _ = zip(*scores)

avg = sum(math_scores) / len(math_scores)

print(avg)







WEAK 4 ( 9-2-26 t0 14-2-26)
solution 1.class Solution:
    def searchInsert(self, nums, target):
        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = (left + right) // 2

            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1

      
        return left
    
solution 2.class Solution(object):
    def combinationSum(self, candidates, target):
        result = []

        def backtrack(start, path, remaining):
            if remaining == 0:
                result.append(path[:])
                return
            if remaining < 0:
                return

            for i in range(start, len(candidates)):
                path.append(candidates[i])
                backtrack(i, path, remaining - candidates[i])  # reuse allowed
                path.pop()

        backtrack(0, [], target)
        return result
    
solution 3. class Solution(object):
    def combinationSum2(self, candidates, target):
        candidates.sort()   # IMPORTANT: sort to handle duplicates
        result = []

        def backtrack(start, path, remaining):
            if remaining == 0:
                result.append(path[:])
                return
            if remaining < 0:
                return

            for i in range(start, len(candidates)):
                # Skip duplicates at the same level
                if i > start and candidates[i] == candidates[i - 1]:
                    continue

                path.append(candidates[i])
                backtrack(i + 1, path, remaining - candidates[i])  # use once
                path.pop()

        backtrack(0, [], target)
        return result
    
solution 4.class Solution(object):
    def jump(self, nums):
        jumps = 0
        current_end = 0
        farthest = 0

        for i in range(len(nums) - 1):
            farthest = max(farthest, i + nums[i])

            if i == current_end:
                jumps += 1
                current_end = farthest

        return jumps

solution 5. class Solution(object):
    def groupAnagrams(self, strs):
        from collections import defaultdict
        
        anagrams = defaultdict(list)

        for s in strs:
            key = ''.join(sorted(s))
            anagrams[key].append(s)

        return list(anagrams.values())

solution 6.  class Solution(object):
    def plusOne(self, digits):
        n = len(digits)

        for i in range(n - 1, -1, -1):
            if digits[i] < 9:
                digits[i] += 1
                return digits
            digits[i] = 0

        # If all digits were 9
        return [1] + digits
    
solution 7. class Solution(object):
    def setZeroes(self, matrix):
        m, n = len(matrix), len(matrix[0])
        
        row0 = False
        col0 = False

        # Check first row
        for j in range(n):
            if matrix[0][j] == 0:
                row0 = True

        # Check first column
        for i in range(m):
            if matrix[i][0] == 0:
                col0 = True

        # Mark zeros
        for i in range(1, m):
            for j in range(1, n):
                if matrix[i][j] == 0:
                    matrix[i][0] = 0
                    matrix[0][j] = 0

        # Zero rows
        for i in range(1, m):
            if matrix[i][0] == 0:
                for j in range(1, n):
                    matrix[i][j] = 0

        # Zero columns
        for j in range(1, n):
            if matrix[0][j] == 0:
                for i in range(1, m):
                    matrix[i][j] = 0

        # Zero first row
        if row0:
            for j in range(n):
                matrix[0][j] = 0

        # Zero first column
        if col0:
            for i in range(m):
                matrix[i][0] = 0

solution 8.class Solution:
    def searchMatrix(self, matrix, target):
        if not matrix or not matrix[0]:
            return False
        
        rows = len(matrix)
        cols = len(matrix[0])
        
        low = 0
        high = rows * cols - 1
        
        while low <= high:
            mid = (low + high) // 2
            r = mid // cols
            c = mid % cols
            
            if matrix[r][c] == target:
                return True
            elif matrix[r][c] < target:
                low = mid + 1
            else:
                high = mid-1
        
        return False

        
solution 9. class Solution(object):
    def sortColors(self, nums):
        low = 0
        mid = 0
        high = len(nums) - 1

        while mid <= high:
            if nums[mid] == 0:
                nums[low], nums[mid] = nums[mid], nums[low]
                low += 1
                mid += 1

            elif nums[mid] == 1:
                mid += 1

            else:  # nums[mid] == 2
                nums[mid], nums[high] = nums[high], nums[mid]
                high -= 1

solution 10. class Solution(object):
    def subsets(self, nums):
        result = []

        def backtrack(index, path):
            # Every path is a valid subset
            result.append(path[:])

            for i in range(index, len(nums)):
                path.append(nums[i])
                backtrack(i + 1, path)
                path.pop()

        backtrack(0, [])
        return result
    
solution 11. class Solution(object):
    def exist(self, board, word):
        m, n = len(board), len(board[0])

        def dfs(i, j, index):
            # All characters matched
            if index == len(word):
                return True

            # Out of bounds or mismatch
            if i < 0 or i >= m or j < 0 or j >= n or board[i][j] != word[index]:
                return False

            # Mark as visited
            temp = board[i][j]
            board[i][j] = '#'

            # Explore 4 directions
            found = (
                dfs(i + 1, j, index + 1) or
                dfs(i - 1, j, index + 1) or
                dfs(i, j + 1, index + 1) or
                dfs(i, j - 1, index + 1)
            )

            # Backtrack
            board[i][j] = temp
            return found

        # Try starting from every cell
        for i in range(m):
            for j in range(n):
                if dfs(i, j, 0):
                    return True

        return False
    
solution 12. class Solution(object):
    def fourSum(self, nums, target):
        nums.sort()
        n = len(nums)
        res = []

        for i in range(n - 3):
            # Skip duplicate i
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            for j in range(i + 1, n - 2):
                # Skip duplicate j
                if j > i + 1 and nums[j] == nums[j - 1]:
                    continue

                left, right = j + 1, n - 1

                while left < right:
                    total = nums[i] + nums[j] + nums[left] + nums[right]

                    if total == target:
                        res.append([nums[i], nums[j], nums[left], nums[right]])
                        left += 1
                        right -= 1

                        # Skip duplicates
                        while left < right and nums[left] == nums[left - 1]:
                            left += 1
                        while left < right and nums[right] == nums[right + 1]:
                            right -= 1

                    elif total < target:
                        left += 1
                    else:
                        right -= 1

        return res
    
question 13.   class Solution(object):
    def search(self, nums, target):
        left, right = 0, len(nums) - 1

        while left <= right:
            mid = (left + right) // 2

            if nums[mid] == target:
                return mid

            # Left half is sorted
            if nums[left] <= nums[mid]:
                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1

            # Right half is sorted
            else:
                if nums[mid] < target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1

        return -1

question 14. class Solution(object):
    def searchRange(self, nums, target):

        def findLeft():
            left, right = 0, len(nums) - 1
            idx = -1

            while left <= right:
                mid = (left + right) // 2
                if nums[mid] >= target:
                    right = mid - 1
                else:
                    left = mid + 1

                if nums[mid] == target:
                    idx = mid

            return idx

        def findRight():
            left, right = 0, len(nums) - 1
            idx = -1

            while left <= right:
                mid = (left + right) // 2
                if nums[mid] <= target:
                    left = mid + 1
                else:
                    right = mid - 1

                if nums[mid] == target:
                    idx = mid

            return idx

        return [findLeft(), findRight()]
    





    WEAK 5 ( 16-2-26 t0 21-2-26)
solution 1. // class Solution:
class Solution:
    def submatrixSum(self, a, n, m, query, q):
        # Step 1: Build prefix sum matrix
        prefix = [[0] * m for _ in range(n)]

        for i in range(n):
            for j in range(m):
                prefix[i][j] = a[i][j]
                if i > 0:
                    prefix[i][j] += prefix[i - 1][j]
                if j > 0:
                    prefix[i][j] += prefix[i][j - 1]
                if i > 0 and j > 0:
                    prefix[i][j] -= prefix[i - 1][j - 1]

        # Step 2: Answer queries
        result = []

        for i in range(q):
            r1, c1, r2, c2 = query[i]

            total = prefix[r2][c2]

            if r1 > 0:
                total -= prefix[r1 - 1][c2]
            if c1 > 0:
                total -= prefix[r2][c1 - 1]
            if r1 > 0 and c1 > 0:
                total += prefix[r1 - 1][c1 - 1]

            result.append(total)

        return result
    
    solution2 2 - class Solution:
    def createFootpath(self, n, m, a, q, queries):
        INF = 10**18

        # Precompute directional minimum matrices
        tl = [[INF]*m for _ in range(n)]
        tr = [[INF]*m for _ in range(n)]
        bl = [[INF]*m for _ in range(n)]
        br = [[INF]*m for _ in range(n)]

        # Top-left
        for i in range(n):
            for j in range(m):
                tl[i][j] = a[i][j]
                if i > 0:
                    tl[i][j] = min(tl[i][j], tl[i-1][j])
                if j > 0:
                    tl[i][j] = min(tl[i][j], tl[i][j-1])

        # Top-right
        for i in range(n):
            for j in range(m-1, -1, -1):
                tr[i][j] = a[i][j]
                if i > 0:
                    tr[i][j] = min(tr[i][j], tr[i-1][j])
                if j < m-1:
                    tr[i][j] = min(tr[i][j], tr[i][j+1])

        # Bottom-left
        for i in range(n-1, -1, -1):
            for j in range(m):
                bl[i][j] = a[i][j]
                if i < n-1:
                    bl[i][j] = min(bl[i][j], bl[i+1][j])
                if j > 0:
                    bl[i][j] = min(bl[i][j], bl[i][j-1])

        # Bottom-right
        for i in range(n-1, -1, -1):
            for j in range(m-1, -1, -1):
                br[i][j] = a[i][j]
                if i < n-1:
                    br[i][j] = min(br[i][j], br[i+1][j])
                if j < m-1:
                    br[i][j] = min(br[i][j], br[i][j+1])

        # Process queries
        ans = []

        for R, C in queries:
            r = R - 1
            c = C - 1
            total = 0

            # Top-left
            if r > 0 and c > 0:
                total += tl[r-1][c-1]

            # Top-right
            if r > 0 and c < m-1:
                total += tr[r-1][c+1]

            # Bottom-left
            if r < n-1 and c > 0:
                total += bl[r+1][c-1]

            # Bottom-right
            if r < n-1 and c < m-1:
                total += br[r+1][c+1]

            ans.append(total)

        return ans
    
    solution 3. import heapq

class Solution:
    def minSteps(self, arr):
        # Initial sum
        total_sum = sum(arr)
        target = total_sum / 2.0

        # Max heap using negative values
        max_heap = [-x for x in arr]
        heapq.heapify(max_heap)

        steps = 0
        curr_sum = total_sum

        while curr_sum > target:
            # Take largest element
            largest = -heapq.heappop(max_heap)

            # Halve it
            half = largest / 2.0

            # Update sum
            curr_sum -= (largest - half)

            # Push back
            heapq.heappush(max_heap, -half)

            steps += 1

        return steps
    
    solution 4.  class Solution:
    def minPeople(self, arr):
        n = len(arr)
        intervals = []

        # Step 1: Build intervals
        for i in range(n):
            if arr[i] != -1:
                left = max(0, i - arr[i])
                right = min(n - 1, i + arr[i])
                intervals.append((left, right))

        # Sort by starting point
        intervals.sort()

        # Step 2: Greedy coverage
        count = 0
        idx = 0
        curr_end = 0
        farthest = 0

        while curr_end <= n - 1:
            # Extend coverage as far as possible
            while idx < len(intervals) and intervals[idx][0] <= curr_end:
                farthest = max(farthest, intervals[idx][1])
                idx += 1

            # If cannot extend further
            if farthest < curr_end:
                return -1

            count += 1
            curr_end = farthest + 1  # move to next uncovered hour

            if curr_end > n - 1:
                break

        return count
    
    solution 5. class Solution:
    def prevSmaller(self, arr):
        stack = []
        result = []

        for x in arr:
            # Remove elements not strictly smaller
            while stack and stack[-1] >= x:
                stack.pop()

            if stack:
                result.append(stack[-1])
            else:
                result.append(-1)

            stack.append(x)

        return result
    solution 6  class Solution:
    def preGreaterEle(self, arr):
        stack = []
        result = []

        for x in arr:
            # Remove elements that are not strictly greater
            while stack and stack[-1] <= x:
                stack.pop()

            if stack:
                result.append(stack[-1])
            else:
                result.append(-1)

            stack.append(x)

        return result
    
    solution 7. class Solution:
    def countSubarrays(self, arr):
        n = len(arr)
        stack = []
        next_smaller = [n] * n  # default: no smaller element to the right

        # Find Next Smaller Element index for each element
        for i in range(n):
            while stack and arr[stack[-1]] > arr[i]:
                idx = stack.pop()
                next_smaller[idx] = i
            stack.append(i)

        # Count valid subarrays
        ans = 0
        for i in range(n):
            ans += next_smaller[i] - i

        return ans
    
    solutuon 8 - class Solution:
    def has132Pattern(self, arr):
        n = len(arr)
        if n < 3:
            return False

        stack = []
        third = float('-inf')  # arr[k]

        # Traverse from right to left
        for i in range(n - 1, -1, -1):
            if arr[i] < third:
                return True

            while stack and arr[i] > stack[-1]:
                third = stack.pop()

            stack.append(arr[i])

        return False
    
    solution 9 -class Solution:
    def maxPeople(self, arr):
        n = len(arr)

        left_block = [-1] * n   # index of nearest >= on left
        right_block = [n] * n   # index of nearest >= on right

        stack = []

        # Nearest >= on the LEFT
        for i in range(n):
            while stack and arr[stack[-1]] < arr[i]:
                stack.pop()
            left_block[i] = stack[-1] if stack else -1
            stack.append(i)

        stack.clear()

        # Nearest >= on the RIGHT
        for i in range(n - 1, -1, -1):
            while stack and arr[stack[-1]] < arr[i]:
                stack.pop()
            right_block[i] = stack[-1] if stack else n
            stack.append(i)

        ans = 0
        for i in range(n):
            visible_left = i - left_block[i] - 1
            visible_right = right_block[i] - i - 1
            ans = max(ans, visible_left + visible_right + 1)

        return ans
    
    solution 10 - class Solution:
    def combinationSum(self, n, k):
        res = []

        def backtrack(start, k, n, path):
            # If exact combination found
            if k == 0 and n == 0:
                res.append(path[:])
                return

            # If invalid
            if k == 0 or n < 0:
                return

            # Try numbers from start to 9
            for num in range(start, 10):
                if num > n:
                    break
                path.append(num)
                backtrack(num + 1, k - 1, n - num, path)
                path.pop()

        backtrack(1, k, n, [])
        return res
    
    solution 11 -  class Solution:
    def equalPartition(self, arr):
        n = len(arr)
        total = sum(arr)
        target = total // 2

        # Required size of one subset
        size1 = n // 2
        size2 = n - size1   # other subset

        used = [False] * n
        result = []

        def backtrack(index, count, curr_sum, subset):
            # If required size reached
            if count == size1:
                if curr_sum == target:
                    result.extend(subset)
                    return True
                return False

            if index == n:
                return False

            # Choose current element
            subset.append(arr[index])
            used[index] = True
            if backtrack(index + 1, count + 1, curr_sum + arr[index], subset):
                return True
            subset.pop()
            used[index] = False

            # Skip current element
            if backtrack(index + 1, count, curr_sum, subset):
                return True

            return False

        backtrack(0, 0, 0, [])

        subset1 = result
        subset2 = [arr[i] for i in range(n) if not used[i]]

        return [subset1, subset2]
    
    solution 12 - class Solution:
    def maxMinDiff(self, arr, k):
        arr.sort()
        n = len(arr)

        # Helper function to check feasibility
        def isPossible(diff):
            count = 1
            last = arr[0]

            for i in range(1, n):
                if arr[i] - last >= diff:
                    count += 1
                    last = arr[i]
                    if count == k:
                        return True
            return False

        low, high = 0, arr[-1] - arr[0]
        ans = 0

        while low <= high:
            mid = (low + high) // 2
            if isPossible(mid):
                ans = mid
                low = mid + 1
            else:
                high = mid - 1

        return ans


        solution 13 - class Solution:
    def countLessEqual(self, arr, x):
        n = len(arr)

        # Step 1: Find pivot (index of minimum element)
        low, high = 0, n - 1
        while low < high:
            mid = (low + high) // 2
            if arr[mid] > arr[high]:
                low = mid + 1
            else:
                high = mid
        pivot = low

        # Helper: count elements <= x in sorted subarray [l..r]
        def countLE(l, r):
            low, high = l, r
            ans = l - 1
            while low <= high:
                mid = (low + high) // 2
                if arr[mid] <= x:
                    ans = mid
                    low = mid + 1
                else:
                    high = mid - 1
            return max(0, ans - l + 1)

        # Step 2: count in both sorted halves
        count = 0
        count += countLE(pivot, n - 1)
        if pivot > 0:
            count += countLE(0, pivot - 1)

        return count

        solution 14 - class Solution{
public:
    long long get_Sum(int n, vector<int>& input)
    {
        long long sum = 0;
        for (int i = 0; i < n; i++) {
            sum += input[i];
        }
        return sum;
    }
};