<?php
class Greeter
{
	private $name;

	function __construct($name) {
		$this->name = $name;
	}

	function greet() {
		$message = "Hello, " . $this->name;
		return $message;
	}
}

$g = new Greeter("World");
echo $g->greet();
