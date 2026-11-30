"""
prerequisits[i] = [a, b] -> b must be taken before a
numCourses to take

Questions:
1. Number of courses == individual elements in prerequisites?
2. Can input be empty?
3. Prerequisites always form pair?

1 -> 0 && 0 -> 1 Output: False (cyclic dependency)

Graph: Courses are nodes, connections between courses - edges.

Solutions:
1. We can traverse the graph, starting from the courses that require no prerequisits, take those courses, and remove those taken courses from prerequisits of next courses.
How to determine which courses have zero prerequisits? We should keep info about how many prerequisits each course have.
Graph: dictionary prerequisite -> [courses] (prerequisite to which courses)
BFS to traverse through courses with zero prerequisits
Time complexity: O(n)? Memory complexity O(n)
"""

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = defaultdict(list)
        in_degrees = [0] * numCourses

        # buid graph and in_degrees array
        for c, p in prerequisites:
            graph[p].append(c)
            in_degrees[c] += 1

        queue = deque()
        # add courses without prerequisits
        for i in range(numCourses):
            if in_degrees[i] == 0:
                queue.append(i)

        # BFS
        finished_courses = set()
        while queue:
            current_course = queue.popleft()
            finished_courses.add(current_course)

            for next_course in graph[current_course]:
                in_degrees[next_course] -= 1
                if in_degrees[next_course] == 0:
                    queue.append(next_course)
        
        return len(finished_courses) == numCourses
        

        

        