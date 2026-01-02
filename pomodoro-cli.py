import os
import time
import sys
import re
import subprocess

def timer(stop_time):
    try:
        start_time = time.time()
        total_time = 0

        while total_time < stop_time:
            total_time = time.time() - start_time
            formatted_time = time.strftime(
                '%H:%M:%S',
                time.gmtime(total_time)
            )
            print(formatted_time,end='\r')
        print()
        return True
    except KeyboardInterrupt:
        print('Program has been exitted')
        sys.exit(0)
    except Exception as e:
        print(f'Exeption Occured: {e}')
        return False

def isValidArg(arg):
    match = re.search(r'^\d+[smh]$',arg,re.IGNORECASE)

    if match:
        return True
    else:
        return False

def help():
    name = sys.argv[0].split('/')
    name = name[len(name)-1]
    print(f'Example usage: {name} -w <work_time> -b <break_time> -s <number_of_sessions>')

def parseArgs(flags):
    if '-h' in flags:
        help()
        sys.exit(0)

    valid_flags = [
        '-b',
        '-w',
        '-s',
        '-h'
    ]

    result = {}

    if '-s' in flags:
        index = flags.index('-s')
        value = flags[index+1]

        if value.isdigit():
            result['-s'] = int(value)
        else:
            print('Invalid arg for -s flag. Please provide a valid session count')

    for i, flag in enumerate(flags):
        if i == 0:
            continue

        if flag[0] == '-':
            if flag in valid_flags:
                arg = flags[i+1]
                if flag == '-w' or flag == '-b':
                    if isValidArg(arg):
                        result[flag] = arg
                    else:
                        print(f'Invalid argument {arg} for {flag}')
                        sys.exit(0)
            else:
                print(f'Invalid flag {flag}')
                sys.exit(0)
        elif not flag[0].isdigit():
            print(f'Invalid flag {flag}')
            sys.exit(0)

    if '-w' not in result:
        print('Working time is not specified. Using 30m')
        result['-w'] = '30m'
    
    if '-b' not in result:
        print('Break time is not specified. Using 15m')
        result['-b'] = '15m'

    return result

def playSound(text):
    if 'linux' in sys.platform and 'termux' in os.environ.get('PATH'):
        command = f'termux-tts-speak {text}'
        try:
            subprocess.run(
                command.split(' ')
            )
        except FileNotFoundError:
            print("Please install termux-api and the TermuxAPI app")
            sys.exit(0)
    else:
        print('\a')

def parseTime(time:str):
    if 's' in time.lower():
        return int(time[:-1])
    elif 'm' in time:
        return int(time[:-1]) * 60
    elif 'h' in time:
        return int(time[:-1]) * 3600
    else:
        print(f'Got invalid number format: {time}')
        return False

if __name__ == '__main__':
    args = parseArgs(sys.argv)
    break_time = parseTime(args["-b"])
    work_time = parseTime(args['-w'])

    formatted_break = time.strftime(
        '%H:%M:%S',
        time.gmtime(break_time)
    )

    formatted_work = time.strftime(
        '%H:%M:%S',
        time.gmtime(work_time)
    )

    print(f'\nStarting {args['-w']} timer for work and {args['-b']} timer for break')

    sessions = 0
    try:
        condition = True
        while condition:
            sessions += 1
            if '-s' in args:
                condition = sessions <= args['-s']
                if not condition:
                    sessions-=1
                    break
                print(f'Session: {sessions}/{args['-s']}')
            else:
                print(f'Session: {sessions}')

            print('Work Time. Will stop at ' + formatted_work)
            timer(work_time)
            playSound('Time for break!')

            print('\nBreak Time. Will stop at ' + formatted_break)
            timer(break_time)
            playSound('Time for work!')

            print()

        print(f'Your total work-break session is {sessions}')
    except KeyboardInterrupt:
        print('Quiting...')
        print(f'Your total work-break session is {sessions}')
        sys.exit(0)
