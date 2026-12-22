class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        student_index = 0
        sandwich_index = 0
        num_students_left = len(students)

        curr_sandwich_wait_cnt = 0

        while curr_sandwich_wait_cnt < num_students_left:

            if student_index >= len(students) or sandwich_index >= len(students):
                return 0
            
            if students[student_index] == sandwiches[sandwich_index]:
                student_index += 1
                sandwich_index += 1
                num_students_left -= 1

                curr_sandwich_wait_cnt = 0
            else:
                students.append(students[student_index])
                student_index += 1

                curr_sandwich_wait_cnt += 1

        return num_students_left