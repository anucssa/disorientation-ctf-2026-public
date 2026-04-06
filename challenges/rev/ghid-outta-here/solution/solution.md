# Solution

Running the file gets us to a password prompt, and we don't have a password (fun fact, it was `PjkbA:>N@9ly9l*1NUF0`, though there's really no way of working this out). Running `strings` on the binary will not get you anywhere, as the flag is encrypted in the `vault/flag.enc` file.

```
$ ./smaug

 _______  _______  _______           _______ 
(  ____ \(       )(  ___  )|\     /|(  ____ \
| (    \/| () () || (   ) || )   ( || (    \/
| (_____ | || || || (___) || |   | || |      
(_____  )| |(_)| ||  ___  || |   | || | ____ 
      ) || |   | || (   ) || |   | || | \_  )
/\____) || )   ( || )   ( || (___) || (___) |
\_______)|/     \||/     \|(_______)(_______)


SMAUG - the Secret Message/Archive Ultimate Guard


Password: asdlkjaf
Incorrect password... ghid outta here!
```

The challenge description hints at Ghidra, the open source software maintained by the NSA. Ghidra allows us to get an idea of what the original C code looked like for this executable. Importantly, it also makes it super easy to make small edits to the executable! Let's import the binary into Ghidra.

<img width="1334" height="779" alt="image" src="https://github.com/user-attachments/assets/d13b4592-5048-4a2c-9e8b-9c4aa31845f4" />

Selecting the `main` function from the symbol tree will bring up the decompilation of `main` - this is Ghidra's best guess at what the C code that made this function looked like before it was compiled.

Skimming through this, we can see that there is an `if` statement that decides if we pass the password check or not.
```c
undefined8 main(void)

{
  undefined8 *puVar1;
  [...]
  uint local_1c;
  
  puts(banner);
  puts("SMAUG - the Secret Message/Archive Ultimate Guard\n\n");
  iVar2 = check_password();
  if (iVar2 == 0) {
    puts("Incorrect password... ghid outta here!");
  }
  else {
    puts("\nFiles in vault:\n(Index: Filename)");
    local_28 = opendir("./vault");
    local_30 = malloc(0x1000);
    local_1c = 0;
    [...]
```
Ghidra allows us to bypass this check by simply inverting the `if` condition! Clicking on `if` in the decompiler view will highlight the corresponding assembly instruction, which is a `JNZ` - Jump Non Zero.
<img width="655" height="230" alt="image" src="https://github.com/user-attachments/assets/e95f5535-9dd9-4d34-87b1-f6ea33a144d3" />
We can right click this instruction and select `Patch Instruction` to change it to a `JZ` - Jump Zero. This means that the program will now let us in when we enter an incorrect password! (in fact, the correct password will now boot us out!)
<img width="898" height="153" alt="image" src="https://github.com/user-attachments/assets/61356bd6-6b9f-4d6a-9f3e-6676d0346a2c" />
Now that we've patched the binary, we can export the program (press the `O` key), and export the file with format `Original File` as `smaug-patched`. Running this new binary (potentially after `chmod +x` to give execute permissions!) will grant us access to the decryption service, which we can use to decrypt the flag!

```
$ ./smaug-patched 

 _______  _______  _______           _______ 
(  ____ \(       )(  ___  )|\     /|(  ____ \
| (    \/| () () || (   ) || )   ( || (    \/
| (_____ | || || || (___) || |   | || |      
(_____  )| |(_)| ||  ___  || |   | || | ____ 
      ) || |   | || (   ) || |   | || | \_  )
/\____) || )   ( || )   ( || (___) || (___) |
\_______)|/     \||/     \|(_______)(_______)


SMAUG - the Secret Message/Archive Ultimate Guard


Password: asdf

Files in vault:
(Index: Filename)
0: secret_messages.enc
1: flag.enc
2: password_list.enc

Index of file to encrypt/decrypt: 1


Selected: flag.enc.
Type E to encrypt, D to decrypt: D
Output filename (<32 characters): flag.txt
$ cat vault/flag.txt 
disorientation{w3l1_Th31f___I_sM31l_y0U}
```
