using Xunit;

namespace @@camel@@.Tests;

public class InfoTests
{
    [Fact]
    public void VersionIsDefined()
    {
        Assert.False(string.IsNullOrEmpty(Info.Version));
    }
}
