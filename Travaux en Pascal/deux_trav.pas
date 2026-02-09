program Calcul_Moyenne;
uses crt;
var maths, info, ang, moy : real;

begin
	writeln('Entrez la note de Maths : ');
	readln(maths);
	writeln('Entrez la note d''Informatique : ');
	readln(info);
	writeln('Entrez la note d''Anglais : ');
	readln(ang);
	
	moy := (maths+info+ang) / 3;
	
	writeln('La moyenne est : ', moy:0:2);
	   if moy >= 12 then
	    writeln('Admis avec Mention Bien')
	    else if (moy > 10) and (moy < 12) then
	     writeln('Admis')
	     else
	     writeln('Ajourné (Doit passer le rattrapage)');
     end.