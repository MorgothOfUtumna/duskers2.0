sample = """1 2 3  
4 5 6  
 789   """

print('\n'.join(' | '.join(3 * [line]) for line in sample.split('\n')))
