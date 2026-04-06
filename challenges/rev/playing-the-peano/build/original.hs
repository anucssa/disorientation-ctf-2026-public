{-# LANGUAGE DataKinds, TypeFamilies, UndecidableInstances, GADTs, AllowAmbiguousTypes #-}
-- DO NOT SERVE THIS FILE (ONLY EXISTS FOR SOLUTION REFERENCE)
data Nat = Z | S Nat

type family Plus (x :: Nat) (y :: Nat) :: Nat where
    Plus 'Z y = y
    Plus ('S x) y = 'S (Plus x y)

type family Mult (x :: Nat) (y :: Nat) :: Nat where
    Mult 'Z y = Z
    Mult x 'Z = Z
    Mult ('S x) y = Plus y (Mult x y)

type family Exp (x :: Nat) (y :: Nat) :: Nat where
    Exp x 'Z = S Z
    Exp x ('S y) = Mult x (Exp x y)

type family TriangleNumber (x :: Nat) :: Nat where
    TriangleNumber 'Z = Z
    TriangleNumber ('S x) = Plus (TriangleNumber x) ('S x)


class IntoInt (n :: Nat) where
  intoInt :: Int

instance IntoInt 'Z where
  intoInt = 0

instance (IntoInt n) => IntoInt ('S n) where
  intoInt = 1 + intoInt @n

main :: IO ()
main = do
    let number = intoInt @(Plus (TriangleNumber (TriangleNumber (TriangleNumber (Exp ('S ('S 'Z)) ('S ('S ('S ('S Z)))))))) ('S ('S Z)))
    let output = "The flag is disorientation{" ++ show number ++ "}"
    putStrLn output
    return ()