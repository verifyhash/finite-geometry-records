// Independent Magma verification script for Release 234
// Verifies all three explicit 6-general sets, full rank, orthogonality, and exact d = 7.

function LoadH(fname, F)
    lines := Split(Read(fname), "\n");
    rows := [];
    for s in lines do
        if #s eq 0 or s[1] eq "#" then continue; end if;
        toks := Split(s, " ");
        row := [];
        for t in toks do
            if #t eq 0 then continue; end if;
            v := StringToInteger(t);
            if #F eq 4 then
                w := PrimitiveElement(F);
                Append(~row, v eq 0 select F!0 else (v eq 1 select F!1 else (v eq 2 select w else w+1)));
            else
                Append(~row, F!v);
            end if;
        end for;
        Append(~rows, row);
    end for;
    return Matrix(F, #rows, #rows[1], &cat rows);
end function;

F4<w> := GF(4);
F3 := GF(3);

// 1. PG(11, 4): [49, 37, 7]_4 and shortened [48, 36, 7]_4, [47, 35, 7]_4
H49 := LoadH("codes/H_gf4_n49_k37_d7.txt", F4);
C49 := Dual(LinearCode(H49));
printf "[49,37]_4: dim=%o, d=%o\n", Dimension(C49), MinimumWeight(C49);
assert Dimension(C49) eq 37 and MinimumWeight(C49) eq 7;

C48 := Dual(LinearCode(Submatrix(H49, 1, 1, 12, 48)));
printf "[48,36]_4: dim=%o, d=%o\n", Dimension(C48), MinimumWeight(C48);
assert Dimension(C48) eq 36 and MinimumWeight(C48) eq 7;

C47 := Dual(LinearCode(Submatrix(H49, 1, 1, 12, 47)));
printf "[47,35]_4: dim=%o, d=%o\n", Dimension(C47), MinimumWeight(C47);
assert Dimension(C47) eq 35 and MinimumWeight(C47) eq 7;

// 2. PG(9, 4): [27, 17, 7]_4
H27 := LoadH("codes/H_gf4_n27_k17_d7.txt", F4);
C27 := Dual(LinearCode(H27));
printf "[27,17]_4: dim=%o, d=%o\n", Dimension(C27), MinimumWeight(C27);
assert Dimension(C27) eq 17 and MinimumWeight(C27) eq 7;

// 3. PG(12, 3): [43, 30, 7]_3
H43 := LoadH("codes/H_gf3_n43_k30_d7.txt", F3);
C43 := Dual(LinearCode(H43));
printf "[43,30]_3: dim=%o, d=%o\n", Dimension(C43), MinimumWeight(C43);
assert Dimension(C43) eq 30 and MinimumWeight(C43) eq 7;

print "ALL MAGMA CHECKS PASSED!";
