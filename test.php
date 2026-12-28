<?php

class Greeter
{
    private $name;

    public function __construct($name)
    {
        $this->name = $name;
    }

    public function greet()
    {
        $message = "Hello, " . $this->name;
        return $message;
    }
}

$g = new Greeter("World");
echo $g->greet();
