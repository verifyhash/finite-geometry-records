// Standalone Magma verification script for Release 174
// Verifies base [19, 8, 3]_2 4 code H_OK2 and lifted [334, 307, 3]_2 4, [670, 639, 3]_2 4 codes.

function LoadParityCheck(filename)
    lines := Split(Read(filename), "\n");
    rows := [l : l in lines | #l gt 0];
    r := #rows;
    n := #rows[1];
    H := ZeroMatrix(GF(2), r, n);
    for i in [1..r] do
        for j in [1..n] do
            if rows[i][j] eq "1" then
                H[i, j] := 1;
            end if;
        end for;
    end for;
    return H;
end function;

H11 := LoadParityCheck("codes/r11_n19_H_OK2.txt");
C11 := Dual(LinearCode(H11));
printf "[19, 8] base: dim=%o, rank(H)=%o, d=%o, R=%o\n", Dimension(C11), Rank(H11), MinimumWeight(C11), CoveringRadius(C11);
assert Dimension(C11) eq 8 and Rank(H11) eq 11 and MinimumWeight(C11) eq 3 and CoveringRadius(C11) eq 4;

H27 := LoadParityCheck("codes/r27_n334_H.txt");
C27 := Dual(LinearCode(H27));
printf "[334, 307] lifted: dim=%o, rank(H)=%o\n", Dimension(C27), Rank(H27);
assert Dimension(C27) eq 307 and Rank(H27) eq 27;

H31 := LoadParityCheck("codes/r31_n670_H.txt");
C31 := Dual(LinearCode(H31));
printf "[670, 639] lifted: dim=%o, rank(H)=%o\n", Dimension(C31), Rank(H31);
assert Dimension(C31) eq 639 and Rank(H31) eq 31;

print "MAGMA VERIFICATION PASSED.";
