<?php

declare(strict_types=1);

namespace @@camel@@\Tests;

use @@camel@@\Version;
use PHPUnit\Framework\TestCase;

final class VersionTest extends TestCase
{
    public function testVersionIsDefined(): void
    {
        $this->assertNotSame('', Version::CURRENT);
    }
}
