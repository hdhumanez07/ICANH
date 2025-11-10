<?php

namespace Tests\Unit;

use Tests\TestCase;
use App\Models\MarcaVehiculo;
use Illuminate\Foundation\Testing\RefreshDatabase;

class MarcaVehiculoTest extends TestCase
{
  use RefreshDatabase;

  /**
   * Test: Crear una marca de vehículo
   */
  public function test_puede_crear_marca_vehiculo(): void
  {
    $marca = MarcaVehiculo::create([
      'nombre_marca' => 'Toyota',
      'pais' => 'Japón'
    ]);

    $this->assertDatabaseHas('marca_vehiculos', [
      'nombre_marca' => 'Toyota',
      'pais' => 'Japón'
    ]);

    $this->assertEquals('Toyota', $marca->nombre_marca);
    $this->assertEquals('Japón', $marca->pais);
  }

  /**
   * Test: El nombre de marca debe ser único
   */
  public function test_nombre_marca_debe_ser_unico(): void
  {
    MarcaVehiculo::create([
      'nombre_marca' => 'Honda',
      'pais' => 'Japón'
    ]);

    $this->expectException(\Illuminate\Database\QueryException::class);

    MarcaVehiculo::create([
      'nombre_marca' => 'Honda',
      'pais' => 'Japón'
    ]);
  }

  /**
   * Test: Una marca puede tener múltiples vehículos
   */
  public function test_marca_puede_tener_vehiculos(): void
  {
    $marca = MarcaVehiculo::factory()->create();

    $this->assertInstanceOf(
      \Illuminate\Database\Eloquent\Collection::class,
      $marca->vehiculos
    );
  }

  /**
   * Test: Actualizar una marca
   */
  public function test_puede_actualizar_marca(): void
  {
    $marca = MarcaVehiculo::create([
      'nombre_marca' => 'Ford',
      'pais' => 'Estados Unidos'
    ]);

    $marca->update(['nombre_marca' => 'Ford Mustang']);

    $this->assertDatabaseHas('marca_vehiculos', [
      'id' => $marca->id,
      'nombre_marca' => 'Ford Mustang'
    ]);
  }

  /**
   * Test: Eliminar una marca
   */
  public function test_puede_eliminar_marca(): void
  {
    $marca = MarcaVehiculo::create([
      'nombre_marca' => 'Chevrolet',
      'pais' => 'Estados Unidos'
    ]);

    $marca->delete();

    $this->assertDatabaseMissing('marca_vehiculos', [
      'id' => $marca->id
    ]);
  }
}
