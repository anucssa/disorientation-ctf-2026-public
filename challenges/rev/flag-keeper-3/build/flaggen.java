
    /**
     * Needs to be commented out before compiled and given to player.
     * */
    private static void flaggen() throws Exception{
        FlagContainer flag = new FlagContainer("Doofy the Dog".toCharArray(),
                "tr*th-s3R1aL!s3d-!@#$%^&*".toCharArray(),
                2952,
                true,
                "s82()@f@(3g93@9*@8vdisuu*8@*fH))@)HHF@HSKnvmmsaksvFROM THE DEPTH OF VOIDorientation{@V2@@(92}ja@9wgU@si@NjF(@9@(2(AuWUV(!" +
                        "92W(9@(G#(@Ge9((@@((d9S(9du@f",
                "@gj@(b9b9299Vje9b*9(@H)@FOA(Fb3ware-of-sh4rksOG@9!((doofy-the-dogGB()202,>>>>>>@@<f9G(h8288");
        FileOutputStream fos = new FileOutputStream("flag.bin");
        ObjectOutputStream oos = new ObjectOutputStream(fos);

        oos.writeObject(flag);
        oos.close();
        fos.close();
    }
    
    public static void flagGet() throws Exception{
        FileInputStream fis = new FileInputStream("flag.bin");
        ObjectInputStream ois = new ObjectInputStream(fis);
        FlagContainer f = (FlagContainer) ois.readObject();
        System.out.println(f.toString());
    }