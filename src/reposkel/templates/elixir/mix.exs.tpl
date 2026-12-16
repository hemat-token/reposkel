defmodule @@camel@@.MixProject do
  use Mix.Project

  def project do
    [
      app: :@@package@@,
      version: "0.1.0",
      elixir: "~> 1.15",
      start_permanent: Mix.env() == :prod,
      description: @@description_ex@@,
      package: package(),
      deps: deps()
    ]
  end

  def application do
    [extra_applications: [:logger]]
  end

  defp package do
    [
      licenses: ["@@license@@"],
      # TODO(AI): Add `links: %{"GitHub" => "<repository URL>"}` once the repository URL is known.
      links: %{}
    ]
  end

  defp deps do
    []
  end
end
