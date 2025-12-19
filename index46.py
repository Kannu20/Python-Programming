# Time Module In Python

# The time Module in Python
# The time module in Python provides a set of functions to work with time-related operations, such as timekeeping, formatting, and time conversions. 
# This module is part of the Python Standard Library and is available in all Python installations, making it a convenient and essential tool for a wide range of applications. 
# In this day 84 tutorial,we'll explore the time module in Python and see how it can be used in different scenarios.

# time.time()
# The time.time() function returns the current time as a floating-point number, 
# representing the number of seconds since the epoch (the point in time when the time module was initialized). 
# The returned value is based on the computer's system clock and is affected by time adjustments made by the operating system, such as daylight saving time. Here's an example:

import time
print(time.time())


# As you can see, the function returns the current time as a floating-point number, which can be used for various purposes, 
# such as measuring the duration of an operation or the elapsed time since a certain point in time.

# time.sleep()
# The time.sleep() function suspends the execution of the current thread for a specified number of seconds. 
# This function can be used to pause the program for a certain period of time, allowing other parts of the program to run,
# or to synchronize the execution of multiple threads. Here's an example:

print("Start:", time.time())
time.sleep(2)
print("End:", time.time())
# Output:
# Start: 1602299933.233374
# End: 1602299935.233376

# As you can see, the function time.sleep() suspends the execution of the program for 2 seconds, allowing other parts of the program to run during that time.

# time.strftime()
# The time.strftime() function formats a time value as a string, based on a specified format. 
# This function is particularly useful for formatting dates and times in a human-readable format, such as for display in a GUI, a log file, or a report. 
# Here's an example:


t = time.localtime()
formatted_time = time.strftime("%Y-%m-%d %H:%M:%S", t)
print(formatted_time)
# Output: 2022-11-08 08:45:33

# As you can see, the function time.strftime() formats the current time (obtained using time.localtime()) as a string, using a specified format. 
# The format string contains codes that represent different parts of the time value, such as the year, the month, the day, the hour, the minute, and the second.

# Conclusion
# The time module in Python provides a set of functions to work with time-related operations, such as timekeeping, formatting, and time conversions. 
# Whether you are writing a script, a library, or an application, the time module is a powerful tool that can help you perform time-related tasks with ease and efficiency. 
# So, if you haven't already, be sure to check out the time module in Python and see how it can help you write better, more efficient code.

# Creating Command Line Utilities in Python
# Command line utilities are programs that can be run from the terminal or command line interface, 
# and they are an essential part of many development workflows.
# In Python, you can create your own command line utilities using the built-in argparse module.

# Syntax
# Here is the basic syntax for creating a command line utility using argparse in Python:

import argparse
parser = argparse.ArgumentParser()
# Add command line arguments
parser.add_argument("arg1", help="description of argument 1")
parser.add_argument("arg2", help="description of argument 2")
# Parse the arguments
args = parser.parse_args()
# Use the arguments in your code
print(args.arg1)
print(args.arg2)

# Examples
# Here are a few examples to help you get started with creating command line utilities in Python:

# Adding optional arguments
# The following example shows how to add an optional argument to your command line utility:

import argparse
parser = argparse.ArgumentParser()
parser.add_argument("-o", "--optional", help="description of optional argument", default="default_value")
args = parser.parse_args()
print(args.optional)

# Adding positional arguments
# The following example shows how to add a positional argument to your command line utility:

import argparse
parser = argparse.ArgumentParser()
parser.add_argument("positional", help="description of positional argument")
args = parser.parse_args()
print(args.positional)

# Adding arguments with type
# The following example shows how to add an argument with a specified type:

import argparse
parser = argparse.ArgumentParser()
parser.add_argument("-n", type=int, help="description of integer argument")
args = parser.parse_args()
print(args.n)

# Conclusion
# Creating command line utilities in Python is a straightforward and flexible process thanks to the argparse module. 
# With a few lines of code, you can create powerful and customizable command line tools that can make your development workflow easier and more efficient.
# Whether you're working on small scripts or large applications, the argparse module is a must-have tool for any Python developer.