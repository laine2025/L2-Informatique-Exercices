<?php
if (isset($_POST['nom']) && isset($_POST['age'])){
    $nom = $_POST['nom'];
    $age = $_POST['age'];
    echo "Bonjour " . $nom . "<br>";
    echo "Vous avez" . $age . "ans<br>";

    if ($age <18){
        echo "Vous êtes mineur";
    }else{
        echo "Vous êtes majeur";
    }
    }

?>