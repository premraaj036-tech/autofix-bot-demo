import java.util.*

class Greeter(
    val name: String,
) {
    fun greet(): String {
        val message = "Hello, " + name
        return message
    }
}

fun main() {
    val g = Greeter("World")
    println(g.greet())
}
