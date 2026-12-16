defmodule @@camel@@Test do
  use ExUnit.Case

  test "version is set" do
    assert @@camel@@.version() != ""
  end
end
