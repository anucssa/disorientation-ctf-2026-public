# Solution

Note that you can attempt to run the JAR file using `java -cp repo.jar com.cisa.ctf.Main`. However to truly understand what's going on, we can use a Java decompiler. There are many versions, the easiest is to use an online tool to do it.

Inspecting the repository requires basic Java knowledge. Starting from the entry point `Main.main(String[])`, we can see it immediately calls a `run` method on a `Server` object, with an `FK3Auth` parsed in. Inspecting `FK3Auth` reveals that password and username comparisons are made between built-in ones in `Registry`. However, you will quickly realise trying to log on won't work, as it is blocked by a security check which is constantly false. Furthermore, the logic to display the flag is missing. 

Checking the `FlagContainer` class, we can see it implements `Serialisable`, which means objects of this class can be serialised and stored as files. Indeed, there is a `flag.bin` given to us. Our goal is simple: interpret `flag.bin`. Luckily, Java provides us with way to decode a serialised file back into the original objects.

To do so, make a simple Java program with a main method, copy the code for `FlagContainer` into a separate class, and deserialise using the Java standard library (very well documented online). 