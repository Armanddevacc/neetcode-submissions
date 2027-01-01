class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        wrong = 0
        queue = deque(students)
        # complexity ?
        curr_sanwiche = sandwiches.pop(0)
        while len(queue) > 0 and wrong < len(queue) :
            student = queue.popleft()
            if(student == curr_sanwiche):
                if(len(sandwiches) > 0):
                    curr_sanwiche = sandwiches.pop(0)
                wrong = 0
            else :
                queue.append(student)
                wrong +=1
        return len(queue)
