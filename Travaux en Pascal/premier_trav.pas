program calcul_nbre_pair;
uses crt;
var N, i , somme : integer;
begin
	writeln('Entrer le nombre : ');
	readln(N);
	somme:=0;
	
	for i := 1 to N do
	begin
		if i mod 2 = 0 then
		  somme := somme + i;
    end;
    writeln('La somme des nombres pairs est:',somme);
end.
