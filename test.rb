class Greeter
  def initialize(name)
    @name = name
  end

  def greet
    'Hello, ' + @name
  end

  def shout
    greet.upcase + '!!!'
  end
end

g = Greeter.new('World')
puts g.greet
puts g.shout
