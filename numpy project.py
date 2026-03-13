# NUMPY PROJECT
import numpy as np
grades = np.random.randint(80,100,size=(5,5))
print(grades)
student_max = np.max(grades,axis=0) 
subject_max = np.max(grades,axis=1)
print("stud-max",student_max)
print('subj_max',subject_max)
student_min = (np.min(grades,axis=0))
subject_min = (np.min(grades,axis=1))
print('student_min',student_min)
print('subject_min',subject_min)
student_avg= (np.mean(grades,axis=0))
subject_avg = (np.mean(grades,axis=1))
print('student_avg',student_avg)
print('subject_avg',student_avg)

