require "test_helper"

class @@camel@@Test < Minitest::Test
  def test_version_is_defined
    refute_nil @@camel@@::VERSION
  end
end
