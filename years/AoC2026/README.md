# Advent of Code 2026
![Collected starts](https://img.shields.io/static/v1?style=for-the-badge&logo=apachespark&label=stars&message=0/50&color=success&logoColor=yellow)

## Tasks
A list of the tasks of this year with explanations, difficulty judgements,
 thoughts and a quick overview of my solutions.

### Personal Difficulty 
- ![](https://via.placeholder.com/15/00ff00/000000?text=+) Very Easy
- ![](https://via.placeholder.com/15/ccff00/000000?text=+) Easy
- ![](https://via.placeholder.com/15/ff9900/000000?text=+) Medium
- ![](https://via.placeholder.com/15/ff0000/000000?text=+) Hard
- ![](https://via.placeholder.com/15/000000/000000?text=+) Very Hard


### ![](https://via.placeholder.com/15/00ff00/000000?text=+) Day 1: Dusty Shed
* **Question:** Find the three most / least common values in a list
* **Solution:** Maintain a dictionary to count each seen number, then sort the dictionary based on the value
* **Thoughts:** Another year has started! Starting off easy, especially compared to last year. Who knows where this train will bring us this year!

### ![](https://via.placeholder.com/15/00ff00/000000?text=+) Day 2: Fulminating Farmland 
* **Question:** Convert letters to numbers to determine how far each instruction moves a pointer across a pattern. Then sort the instructions based on their maximal distance from each other.
* **Solution:** The 'optimization' reordering is maximized when grouping all letters 'r' then 'v', 'b' 'g', 'y', 'o' in order. Measuring how much the pointer moves is not too difficult by subtracting the current position of the pointer from the next position in the pattern with modulo 6. ```moved_steps = (pattern_index_of_instrution - current_position) % 6```
* **Thoughts:** It's already starting to get trickier. Still an easy challenge, but it took some time to figure out the pattern and the optimal instruction strategy.

### ![](https://via.placeholder.com/15/00ff00/000000?text=+) Day 3: Foggy Forest 
* **Question:** Find (rotated) squares in a grid pattern
* **Solution:** Consider each point in the grid as a top-left position of the square. Check every possible size and rotation square from that position.
* **Thoughts:** Nice puzzle. Easy to spot a solution but you can easily make a small mistake. In part 2 I forgot that I hard checked the top-left point as being on the square, which is the case for part 1 but not part 2.

### ![](https://via.placeholder.com/15/ccff00/000000?text=+) Day 4: Perilous Pier 
* **Question:** Determine the shortest length of a pattern that will 'tile' a whole pattern that contains unknowns. 
* **Solution:** Each position in a given pattern has to match all the characters in a given string at the locations that where the index of the string modulo the pattern length is equal to the index of the characater of the pattern. In short, the first character in the pattern of length 3 will match the first, fourth, seventh, etc index of the given string. A pattern is valid as long as these matches in the string consists of only wild cards and 1 other character, for all indexes of the pattern. Check each index of possible pattern lengths for that property to find the minimal required pattern length.
* **Thoughts:** The complexity is increasing. A fun puzzle where it took some reading and thinking before understanding the required logic.

### ![](https://via.placeholder.com/15/ff9900/000000?text=+) Day 5: Rhythmic Factory 
* **Question:** Which numbers can be reached using any number of operations from a given set.
* **Solution:** Keep track of which numbers have been found and which haven't been checked. Check each unchecked number against all possible operations and add new numbers to the reached and unchecked trackers.
* **Thoughts:** I first tried the naive way to check all combinations, maybe to was feasible. Nine possible operations isn't that much, but I forgot that they can be infinitely stacked resulting in many different possibilities. After a bit of thinkering it was clear that the correct method was to look from the possible numbers perspective instead of the operations perspective. For now classed as medium because it did take me some time to figure it out, might readjust later as the challenge itself is actually fairly straight forward.

### ![](https://via.placeholder.com/15/ffffff/000000?text=+) Day 6: 
* **Question:** 
* **Solution:** 
* **Thoughts:** 

### ![](https://via.placeholder.com/15/ffffff/000000?text=+) Day 7: 
* **Question:** 
* **Solution:** 
* **Thoughts:** 

### ![](https://via.placeholder.com/15/ffffff/000000?text=+) Day 8: 
* **Question:** 
* **Solution:** 
* **Thoughts:** 

### ![](https://via.placeholder.com/15/ffffff/000000?text=+) Day 9: 
* **Question:** 
* **Solution:** 
* **Thoughts:** 

### ![](https://via.placeholder.com/15/ffffff/000000?text=+) Day 10: 
* **Question:** 
* **Solution:** 
* **Thoughts:** 

### ![](https://via.placeholder.com/15/ffffff/000000?text=+) Day 11: 
* **Question:** 
* **Solution:** 
* **Thoughts:** 

### ![](https://via.placeholder.com/15/ffffff/000000?text=+) Day 12: 
* **Question:** 
* **Solution:** 
* **Thoughts:** 
