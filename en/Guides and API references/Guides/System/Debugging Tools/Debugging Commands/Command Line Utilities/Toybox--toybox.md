---
title: "Toybox"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/toybox
fileName: toybox
lang: en
section: "Guides and API references > Guides > System > Debugging Tools > Debugging Commands > Command Line Utilities"
updated: "2026-12-02 11:53:02"
---
# Toybox

Toybox is a lightweight collection of Linux command line utilities. It combines many common Linux command line utilities into a single executable file.

#### Prerequisites

#### Usage 1

- Connect the device properly.
- Run the hdc shell command to enter the command line execution mode.

#### Usage 2

- Enter the application sandbox.

#### Command Description

Toybox can be executed in either of the following ways:

- toybox [COMMAND] [ARGUMENTS...]
- Run [COMMAND] [ARGUMENTS...] directly.

**[COMMAND]** can be any command supported by toybox. You can run the **toybox** command without any arguments to query the supported commands.

**[ARGUMENTS...]** lists the arguments required by **[COMMAND]**.

In the current version, different devices support different **toybox** commands. You can run the **toybox** command to obtain the full list of commands supported by the device.

#### Help Command

Format: toybox [--long | --help | --version | [COMMAND] [ARGUMENTS...]]

| Option | Parameter | Description |
| --- | --- | --- |
| --help | NA | Displays the command help. |
| --long | NA | Displays all supported commands along with their respective installation path. |
| --version | NA | Displays the version number. |
| NA | NA | Displays all supported commands. |
| [COMMAND] | [ARGUMENTS] | Runs a specific command. Most commands also support the **--help** and **--version** parameters. |

Format: help [-ahu] [COMMAND]

| Parameter | Description |
| --- | --- |
| COMMAND | Displays the help information about a command. **[COMMAND]** can be any command supported by toybox. |

| Option | Description |
| --- | --- |
| -a | Displays the help information about all commands. |
| -h | Displays the help information about the **help** command. |
| -u | Displays the help information about the **help** command in HTML format. |

#### Mathematics and Basic Computer Functions

| Command | Description |
| --- | --- |
| factor | Factors an integer. usage: factor [-hx] NUMBER... |
| mcookie | Generates a 128-bit strong random number. usage: mcookie [-vV] |
| mkpasswd | Encrypts a password. usage: mkpasswd [-P FD] [-m TYPE] [-S SALT] [PASSWORD] [SALT] |
| uuidgen | Creates and prints a new RFC4122 random UUID. usage: uuidgen |

#### Device Operations

| Command | Description |
| --- | --- |
| chvt | Switches to virtual device N. usage: chvt NUM |
| chroot | Runs a command in the specified root directory. usage: chroot NEWROOT [COMMAND [ARG...]] |
| clear | Clears the terminal. usage: clear |
| nohup | Runs a command independent of the terminal. usage: nohup COMMAND... |
| tty | Displays the name of the device connected to the standard input device. usage: tty [-s] |
| reset | Resets the terminal. usage: reset |

#### sh Logical Commands

| Command | Description |
| --- | --- |
| false | Returns a non-zero value. usage: false |
| test | Performs a test and returns **true** or **false**. If no parameter is carried, **false** is returned. usage: test [-bcdefghkLprSsuwx PATH] [-nz STRING] [-t FD] [X ?? Y] |
| true | Returns zero. usage: true |
| yes | Outputs lines repeatedly until it is killed. If no parameter is carried, **y** is returned. usage: yes [args...] |

#### System Operations

| Command | Description |
| --- | --- |
| dmesg | Displays or controls the kernel ring buffer. usage: dmesg [-Cc] [-r \| -t \| -T] [-n LEVEL] [-s SIZE] [-w \| -W] |
| getconf | Obtains system configuration values. Some values require the **path** parameter. usage: getconf -a [PATH] \| -l \| NAME [PATH] |
| env | Sets the environment for command execution or lists environment variables. usage: env [-0i] [-e FILE] [-u NAME] [NAME=VALUE...] [COMMAND...] |
| hostname | Obtains the current host name. usage: hostname [-bdsf] [-F FILENAME] [newname] |
| insmod | Loads a kernel module. usage: insmod MODULE [OPTION...] |
| lsmod | Displays the loaded modules, as well as their sizes and dependencies. usage: lsmod |
| nproc | Prints the number of processors. usage: nproc [--all] |
| printenv | Prints environment variables. usage: printenv [-0] [env_var...] |
| rmmod | Uninstalls a kernel module. usage: rmmod [-wf] MODULE... |
| swapoff | Deactivates a swap space. usage: swapoff FILE |
| swapon | Activates a swap partition in a specified device or file. usage: swapon [-d] [-p priority] filename |
| uname | Prints system information. usage: uname [-asnrvmo] |
| vmstat | Prints virtual memory information. usage: vmstat [-n] [DELAY [COUNT]] |

#### Time and Date

| Command | Description |
| --- | --- |
| cal | Prints a calendar. usage: cal [-h] [[[DAY] MONTH] YEAR] |
| date | Sets or obtains the current date and time. usage: date [-u] [-I RES] [-r FILE] [-d DATE] [+DISPLAY_FORMAT] [-D SET_FORMAT] [SET] |
| sleep | Waits before exiting. The value can be a decimal. The optional suffix can be "m" (minute), "h" (hour), "d" (day), or "s" (second, default value). usage: sleep DURATION... |
| time | Runs the command line and reports the real time, user time, and system time (in seconds). The real time is the wall clock time, the user time is the actual CPU time spend in user-mode, and the system time is the actual CPU time sped in the kernel. usage: time [-pv] COMMAND... |
| uptime | Displays the current time, how long the system has been running, the number of users, and the average system load in the past 1, 5, and 15 minutes. usage: uptime [-ps] |
| usleep | Waits for the configured time before exiting, in microseconds. usage: usleep MICROSECONDS |

#### Login User Operations

| Command | Description |
| --- | --- |
| groups | Prints the group to which the user belongs. usage: groups [user] |
| id | Prints the user and group ID. usage: id [-Ggnru] [USER...] |
| logname/whoami | Prints the current user name. usage: logname/whoami |
| who | Prints information about logged in users. usage: who |
| w | Displays the user login information and login time. usage: w |

#### Process Operations

| Command | Description |
| --- | --- |
| iotop | Sorts processes based on the I/O priority. usage: iotop [-AaKObq] [-n NUMBER] [-d SECONDS] [-p PID,] [-u USER,] |
| kill | Sends a signal to a process. usage: kill [-l [SIGNAL] \| -s SIGNAL \| -SIGNAL] pid... |
| killall | Sends a signal (**SIGTERM** by default) to all processes with the given name. usage: killall [-l] [-iqv] [-SIGNAL \| -s SIGNAL] PROCESS_NAME... |
| pidof | Prints the PIDs of all processes with the given name. usage: pidof [-s] [-o omitpid[,omitpid...]] [NAME...] |
| pkill | Kills a process by process name. usage: pkill [-fnovx] [-SIGNAL \| -l SIGNAL] [PATTERN] [-G GID,] [-g PGRP,] [-P PPID,] [-s SID,] [-t TERM,] [-U UID,] [-u EUID,] |
| ps | Displays information of a process. usage: ps [-AadefLlnwZ] [-gG GROUP,] [-k FIELD,] [-o FIELD,] [-p PID,] [-t TTY,] [-uU USER,] |
| pwdx | Prints the working directory of a process. usage: pwdx PID... |
| renice | Adjusts the priority of processes, process groups, and user-level processes. usage: renice [-gpu] -n INCREMENT ID... |
| setsid | Runs a command in a new session. usage: setsid [-t] command [args...] |
| taskset | Starts a task that runs only on a specified processor, or modifies the processor affinity of an existing process. usage: taskset [-ap] [mask] [PID \| cmd [args...]] |
| timeout | Runs a command in a child process and if the command execution is not finished within a time limit, sends a signal. The value of **DURATION** can be a decimal. The optional suffix can be "m" (minute), "h" (hour), "d" (day), or "s" (second, default value). usage: timeout [-k DURATION] [-s SIGNAL] DURATION COMMAND... |
| top | Displays process information in real time. usage: top [-Hhbq] [-k FIELD,] [-o FIELD,] [-s SORT] [-n NUMBER] [-m LINES] [-d SECONDS] [-p PID,] [-u USER,] |
| nice | Runs a command with a specified priority. usage: nice [-n PRIORITY] COMMAND... |
| nsenter | Runs a command in a specific namespace. usage: nsenter [-t pid] [-F] [-i] [-m] [-n] [-p] [-u] [-U] COMMAND... |
| ulimit/prlimit | Displays or sets the resource limit of a process. usage: ulimit/prlimit [-P PID] [-SHRacdefilmnpqrstuv] [LIMIT] |
| watch | Runs the specified commands at a given interval (specified by **-n**, in seconds) and displays the execution result. You can press **q** to exit the command execution. usage: watch [-tebx] [-n SEC] COMMAND... |
| xargs | Runs the command line one or more times, carrying parameters from the standard input device. usage: xargs [-0Pprt] [-snE STR] COMMAND... |

#### Device Node Operations

| Command | Description |
| --- | --- |
| df | Displays the total, used, and free disk space of each file system passed in. If no parameter is carried, all loaded file systems are displayed. usage: df [-aHhikP] [-t TYPE] [FILE...] |
| du | Displays the disk usage with files and directories. usage: du [-d N] [-abcHKkLlmsx] [FILE...] |
| free | Displays the total, available, and used amount of physical memory and swap space. usage: free [-bkmgt] |
| freeramdisk | Releases all memory of a specified RAM disk. usage: freeramdisk [RAM device] |
| fstype | Prints the type of a file system. usage: fstype DEV... |
| fsync | Synchronizes the file status with the storage device. usage: fsync [-d] [FILE...] |
| lspci | Displays PCI device information. usage: lspci [-ekmn] [-i FILE ] |
| lsusb | Displays USB device information. usage: lsusb |
| mount | Mounts a new file system to the directory. If no parameter is carried, the existing mounts are displayed. usage: mount [-afFrsvw] [-t TYPE] [-o OPTION,] [[DEVICE] DIR] |
| mountpoint | Checks whether a directory or device is a mount point. usage: mountpoint [-qd] DIR mountpoint [-qx] DEVICE |
| sync | Writes cached data to disks. usage: sync |
| sysctl | Reads and writes the system control data in **/proc/sys.** usage: sysctl [-aAeNnqw] [-p [FILE] \| KEY[=VALUE]...] |
| umount | Unmounts a file system. usage: umount [-a [-t TYPE[,TYPE...]]] [-vrfD] [DIR...] |

#### Network Operations

| Command | Description |
| --- | --- |
| ftpget/ftpput | Communicates with an FTP server and supports operations such as reading, writing, and listing files. The **ftpget** command contains the **-g** option. The **ftpput** command contains the **-s** option. usage: ftpget/ftpput [-cvgslLmMdD] [-p PORT] [-P PASSWORD] [-u USER] HOST [LOCAL] REMOTE |
| ifconfig | Displays or configures a network interface. usage: ifconfig [-aS] [INTERFACE [ACTION...]] |
| netstat | Displays network information. usage: netstat [-pWrxwutneal] |
| ping/ping6 | Checks network connectivity. The **ping6** command contains the **-6** option. usage: ping/ping6 [OPTIONS] HOST |
| telnet | Connects to a Telnet server. usage: telnet HOST [PORT] |
| traceroute/traceroute6 | Traces the path that a message takes from your PC to a host. The **traceroute6** command contains the **-6** option. usage: traceroute [-46FUIldnvr] [-f 1ST_TTL] [-m MAXTTL] [-p PORT] [-q PROBES] [-s SRC_IP] [-t TOS] [-w WAIT_SEC] [-g GATEWAY] [-i IFACE] [-z PAUSE_MSEC] HOST [BYTES] usage: traceroute6 [-dnrv] [-m MAXTTL] [-p PORT] [-q PROBES][-s SRC_IP] [-t TOS] [-w WAIT_SEC] [-i IFACE] HOST [BYTES] |
| wget | Downloads resources from the network. usage: wget [OPTIONS]... [URL] [OPTIONS] = --max-redirect x -d -O filename -p data |

#### File Operations

| Command | Description |
| --- | --- |
| awk | Filters and analyzes document content. usage: awk [-F sepstring] [-v assignment]... program [argument...] or: awk [-F sepstring] -f progfile [-f progfile]... [-v assignment]... [argument...] |
| base64 | Uses the Base64 algorithm for encryption and decryption. usage: base64 [-di] [-w COLUMNS] [FILE...] |
| basename | Returns the non-directory portion of a path name after removing its suffix. usage: basename [-a] [-s SUFFIX] NAME... \| NAME [SUFFIX] |
| cat | Copies (Concatenates) a file to a standard output device. If no file is specified, the command reads from the standard input device. "-" indicates a standard input device. usage: cat [-etuv] [FILE...] |
| chcon | Modifies the SELinux security context of a file. usage: chcon [-hRv] CONTEXT FILE... |
| chgrp/chown | Modifies the group of a file. usage: chgrp/chown [-RHLP] [-fvh] GROUP FILE... |
| chmod | Changes the mode of a file (recursively with **-R**). usage: chmod [-R] MODE FILE... |
| cksum | Outputs the checksum, length, and file name of a file using 32-bit CRC algorithm. If no file is specified, the command reads from the standard input device. "-" indicates a standard input device. usage: cksum [-HIPLN] [FILE...] |
| cmp | Compares the contents of files. (If only one file is specified, the command compares the file contents with the contents of the standard input device). You can specify whether to skip a certain number of bytes at the beginning. usage: cmp [-ls] [-n LEN] FILE1 [FILE2 [SKIP1 [SKIP2]]] |
| comm | Reads the contents from **FILE1** and **FILE2** in sequence and outputs three text columns: lines only in **FILE1**, lines only in **FILE2**, and lines in both files. "-" indicates a standard input device. usage: comm [-123] FILE1 FILE2 |
| count | Copies the standard input device to the standard output device and displays a simple progress indicator to the standard error output **stderr**. usage: count [-l] |
| cp | Copies the contents from **SOURCE** to **DEST**. If there are multiple sources, **DEST** must be a directory. usage: cp [-aDdFfHiLlnPpRrsTuv] [--preserve=motcxa] [-t TARGET] SOURCE... [DEST] |
| cpio | Reads and writes files from the **cpio** archive in the **newc** format. usage: cpio -{o \| t \| i \| p DEST} [-v] [--verbose] [-F FILE] [--no-preserve-owner] [ignored: -mdu -H newc] |
| crc32 | Outputs the crc32 checksum of each file. usage: crc32 [file...] |
| cut | Prints selected parts of lines from each file to the standard output device. Each selection list is separated by a comma, which can be a number (counted from 1) or a range separated by a dash (where **X-** indicates X to the end of the line, and **-X** indicates from the start to X). usage: cut [-Ds] [-bcCfF LIST] [-dO DELIM] [FILE...] |
| dd | Converts and copies a file. It can be used to create disk images, back up data, and convert character encoding. usage: dd [if \| of=FILE] [ibs \| obs \| bs \| count \| seek \| skip=N] [conv \| status \| iflag \| oflag=FLAG[,FLAG...]] |
| diff | Compares files or folders and outputs their differences. usage: diff [-abBdiNqrTstw] [-L LABEL] [-S FILE] [-U LINES] [-F REGEX ] FILE1 FILE2 |
| dirname | Displays the directory portion of a path. usage: dirname PATH... |
| dos2unix | Converts the newline format in a file from DOS "\r\n" to Unix "\n". If no file is specified, the command reads from the standard input device. "-" indicates a standard input device. usage: dos2unix [FILE...] |
| echo | Writes each parameter to the standard output device. Each parameter is separated by a space followed by a newline. usage: echo [-Een] [ARG...] |
| grep/egrep/fgrep | Displays the lines that match a regular expression. If **-e** is not specified, the first parameter is the regular expression to match. If no file is specified (or the file name is "-"), the command reads from the standard input device. If a match is found, 0 is returned. If no match is found, 1 is returned. If an error occurs during the command execution, 2 is returned. The **egrep** command has the **-E** option, and the **fgrep** command has the **-F** option. The **-E** and **-F** options cannot be used at the same time. usage: grep/egrep/fgrep [-EFrivwcloqsHbhn] [-ABC NUM] [-m MAX] [-e REGEX]... [-MS PATTERN]... [-f REGFILE] [FILE]... |
| gzip | Compresses a file. usage: gzip [-19cdfkt] [FILE...] |
| expand | Expands a tab to a space based on the input parameter. usage: expand [-t TABLIST] [FILE...] |
| fallocate | Reserves space for a file in a file system. usage: fallocate [-o OFFSET] -l SIZE FILE |
| file | Checks a file and describes its content type. usage: file [-bhLs] [FILE...] |
| find | Finds a file in the directory. usage: find [-HL] [DIR...] [<options>] |
| flock | Manages the advisory lock. usage: flock [-sxun] fd |
| fmt | Reformats the input into lines of a given length, preserves the existing indentation levels, and writes the result to standard output. usage: fmt [-w WIDTH] [FILE...] |
| gunzip | Decompresses a file. If no file is specified, the command decompresses the standard input device as a standard output device. After the command is successfully executed, the input file is deleted and replaced with a new file without the file name extension .gz. usage: gunzip [-cfkt] [FILE...] |
| head | Copies the first line in a file to the standard output device. If no file is specified, the command reads from the standard input device. "-" indicates a standard input device. usage: head [-cn NUM] [-qv] [FILE...] |
| hexedit | Edits a hexadecimal file. All modifications are written to disk immediately. usage: hexedit [-r] FILE |
| iconv | Converts the encoding format of a file. usage: iconv [-f FROM] [-t TO] [FILE...] |
| inotifyd | Runs a specified program when a file system event occurs. usage: inotifyd PROG FILE[:MASK] ... |
| install | Copies a file and sets its attributes. usage: install [-dDpsv] [-o USER] [-g GROUP] [-m MODE] [-t TARGET] [SOURCE...] [DEST] |
| link | Creates a hard link for a file. usage: link FILE NEWLINK |
| ln | Creates a soft or hard link between **FROM** and **TO**. usage: ln [-fnrsTv] [-t DIR] [FROM...] TO |
| ls | Lists the files or folders in the current directory. usage: ls [-1ACFHLNRSUXZabcdfghilmnopqrstuwx] [--color[=auto]] [FILE...] |
| lsattr | Lists the file attributes on the Linux file system. usage: lsattr [-Radlv] [Files...] |
| lsof | Lists all open files that belong to the active processes, or lists the processes that use the listed file. usage: lsof [-lt] [-p PID1,PID2,...] [FILE...] |
| md5sum | Calculates the hash of each input file. If no file is specified, the command reads from the standard input device. Each input file outputs a line of hash followed by a file name. usage: ???sum [-bcs] [FILE]... |
| mkdir | Creates one or more directories. usage: mkdir [-vp] [-m MODE] [DIR...] |
| mkfifo | Creates a FIFO file (named pipe). usage: mkfifo [NAME...] |
| mkswap | Creates a swap space in Linux. usage: mkswap [-L LABEL] DEVICE |
| mktemp | Safely creates a file **DIR/TEMPLATE** and prints its name. usage: mktemp [-dqu] [-p DIR] [TEMPLATE] |
| mknod | Creates a special file (**b** is a block device, **c** or **u** is a character device, and **p** is a named pipe). usage: mknod [-m MODE] NAME TYPE [MAJOR MINOR] |
| more | Views a file one page at a time. usage: more [FILE...] |
| mv | Moves or renames a file. usage: mv [-FfinTvx] [-t TARGET] SOURCE... [DEST] |
| nl | Adds a line number to an input file. usage: nl [-E] [-l #] [-b MODE] [-n STYLE] [-s SEPARATOR] [-v #] [-w WIDTH] [FILE...] |
| od | Dumps data in octal/hexadecimal format. usage: od [-bcdosxv] [-j #] [-N #] [-w #] [-A doxn] [-t acdfoux[#]] |
| paste | Merges corresponding lines from each input file. usage: paste [-s] [-d DELIMITERS] [FILE...] |
| patch | Applies a unified diff file to one or more files. usage: patch [-d DIR] [-i file] [-p depth] [-Rlsu] [--dry-run] |
| pgrep | Searches for a process. **PATTERN** is an extended regular expression used to check command names. usage: pgrep [-clfnovx] [-d DELIM] [-L SIGNAL] [PATTERN] [-G GID,] [-g PGRP,] [-P PPID,] [-s SID,] [-t TERM,] [-U UID,] [-u EUID,] |
| printf | Uses printf in C to format and print parameters based on the **FORMAT**. usage: printf FORMAT [ARGUMENT...] |
| pwd | Prints the working (current) directory. usage: pwd [-L \| -P] |
| readahead | Preloads a file to the disk cache. usage: readahead FILE... |
| readlink | Prints what the symbolic link points to if no options are carried. If it is not a symbolic link, an error is returned. usage: readlink [-efmnqz] FILE... |
| realpath | Displays the standard absolute path name. usage: realpath [-LPemqsz] [--relative-base DIR] [-R DIR] FILE... |
| rev | Outputs each line in reverse order. usage: rev [FILE...] |
| rm | Removes a file. usage: rm [-fiRrv] FILE... |
| rmdir | Removes one or more directories. usage: rmdir [-p] [DIR...] |
| sed | Stream editor that applies the edit script to the input line. usage: sed [-inrszE] [-e SCRIPT]... \| SCRIPT [-f SCRIPT_FILE]... [FILE...] |
| seq | Counts in ascending order from the beginning (specified by **first**) to the end (specified by **last**). If no parameter is carried, the default value is 1. The parameter can be a negative number or a floating point number. usage: seq [-w \| -f fmt_str] [-s sep_str] [first] [increment] last |
| setfattr | Writes POSIX extended attributes. usage: setfattr [-h] [-x \| -n NAME] [-v VALUE] FILE... |
| sha1sum/sha256sum | Calculates the SHA hash value. usage: ???sum [-bcs] [FILE]... |
| shred | Securely deletes files (overwrite file contents with random data). usage: shred [-fuxz] [-n COUNT] [-o OFFSET] [-s SIZE] FILE... |
| sort | Sorts all lines of text from the input file (or standard input device) to the standard output device. usage: sort [-Mbcdfginrsuz] [FILE...] [-k#[,#[x]] [-t X]] [-o FILE] |
| split | Copies input (or standard input device) data to a series of output (or "x") files with alphabetically increasing suffix (aa, ab, ac, ... az, ba, bb...). usage: split [-a SUFFIX_LEN] [-b BYTES] [-l LINES] [-n PARTS] [INPUT [OUTPUT]] |
| stat | Displays the status of a file or file system. usage: stat [-tfL] [-c FORMAT] FILE... |
| strings | Displays printable strings in a binary file. usage: strings [-fo] [-t oxd] [-n LEN] [FILE...] |
| tac | Outputs lines in reverse order. usage: tac [FILE...] |
| tail | Copies the last lines in a file to the standard output device. "-" indicates a standard input device. usage: tail [-n \| c NUMBER] [-f \| F] [-s SECONDS] [FILE...] |
| tar | Creates, extracts, or lists files in a .tar file. usage: tar [-cxt] [-fvohmjkOS] [-XTCf NAME] [--selinux] [FILE...] |
| tee | Copies the standard input device to each listed file, and also to the standard output device. "-" indicates a standard output device. usage: tee [-ai] [FILE...] |
| touch | Updates the access and modification time of each file to the current time. usage: touch [-amch] [-d DATE] [-t TIME] [-r FILE] FILE... |
| truncate | Sets the length of the file, sparsely expanding if necessary. usage: truncate [-c] -s SIZE file... |
| uniq | Reports or filters duplicate lines in a file. usage: uniq [-cduiz] [-w MAXCHARS] [-f FIELDS] [-s CHAR] [INFILE [OUTFILE]] |
| unix2dos | Converts the newline format from Unix "\n" to DOS "\r\n". If no file is specified, the command reads from the standard input device. "-" indicates a standard input device. usage: unix2dos [FILE...] |
| unlink | Removes a file. usage: unlink FILE |
| uudecode | Decodes a file from the standard input device (or INFILE). usage: uudecode [-o OUTFILE] [INFILE] |
| uuencode | Encodes data on a standard input device (or file) and outputs the encoded data to a standard output device. The output contains **encode-filename**. usage: uuencode [-m] [INFILE] ENCODE_FILENAME |
| wc | Counts the number of lines, words, and characters in the input. usage: wc [-Llwcm] [FILE...] |
| which | Searches **$PATH** for executable files that match the specified file name. usage: which [-a] filename ... |
| xxd | Displays the file content in hexadecimal format. If no file is specified, the command reads from the standard input device. usage: xxd [-eipr] [-cglos N] [file] |
| zcat | Decompress the file to the standard output device. It is similar to **gzip -dc**. usage: zcat [-f] [FILE...] |

#### FAQs

#### What should I do if "Unknown COMMAND xxx" is displayed?

If the error message "Unknown COMMAND xxx" is displayed when you input **xxx**, **toybox xxx**, or **help xxx** in the command line, the toybox does not support the **xxx** command.

If the command is mentioned in this document, it means that the command was not compiled for the product. You can visit the HUAWEI Developers website and click **Online ticket submission** under [Support](https://developer.huawei.com/consumer/en/support/) for help.

#### What should I do if "Operation not permitted" or "Permission denied" is displayed?

Toybox contains a large number of commands for operating files and processes. If you do not have the permission on the operated object, an error is reported.

1. The permission is missing. Check whether you have the read, write, and execute permissions on the file and its folder.
2. SELinux interception. You can search kernel logs for the keyword "avc: denied".

Example:

If error message similar to "avc: denied { xxx } for comm='ls' xxxxxx" is displayed, the **ls** command triggers SELinux interception.

If you encounter a permission issue and need to run this command, visit the HUAWEI Developers website and click **Online ticket submission** under [Support](https://developer.huawei.com/consumer/en/support/) for help.

#### What should I do if other standard Linux errors are reported?

Most toybox commands are used to call the kernel. When an error occurs, **perror** is used to print the text corresponding to the Linux kernel error code.

Common errors are as follows: "File exists", "Not a directory", and "Read-only file system".

These errors are standard Linux errors. You can query the error causes by referring to related Linux documents. Check whether the command parameters or command format is correct based on the error information.

Example:

When a file is created in a read-only file system, the error message "Read-only file system" is displayed.

The **cat** command can be used to print a file. If you use this command to print a directory, the error message "Is a directory" is displayed.

If you run the **ls** command to view a file or directory that does not exist, the error message "No such file or directory" is displayed.

#### What should I do if a command does not comply with the toybox description?

If the command parameters input in the shell are inconsistent with the toybox command parameters, the possible causes are as follows:

1. The shell implementation instead of toybox is invoked.
  For commands such as **time**, **test**, **pwd**, **realpath**, **ulimit**, and **kill**, shell uses its own implementation.
  To invoke a toybox command, use the format of **toybox [COMMAND] [ARGUMENTS...]**.
2. The device does not configure this command for toybox, but has another implementation.
  To invoke a toybox command, use the format of **toybox [COMMAND] [ARGUMENTS...]**.
