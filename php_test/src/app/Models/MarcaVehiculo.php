<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Factories\HasFactory;
use Illuminate\Database\Eloquent\Model;
use Illuminate\Database\Eloquent\Relations\HasMany;

/**
 * Modelo MarcaVehiculo
 * 
 * Representa una marca de vehículo con su país de origen.
 * 
 * @package App\Models
 * @author ICANH
 * @version 1.0.0
 * 
 * @property int $id ID único de la marca
 * @property string $nombre_marca Nombre de la marca (único)
 * @property string $pais País de origen de la marca
 * @property \Illuminate\Support\Carbon $created_at Fecha de creación
 * @property \Illuminate\Support\Carbon $updated_at Fecha de última actualización
 * 
 * @property-read \Illuminate\Database\Eloquent\Collection|\App\Models\Vehiculo[] $vehiculos
 */
class MarcaVehiculo extends Model
{
  use HasFactory;

  /**
   * Los atributos que son asignables en masa.
   *
   * @var array<int, string>
   */
  protected $fillable = [
    'nombre_marca',
    'pais',
  ];

  /**
   * Relación uno a muchos con Vehiculo
   * 
   * Obtiene todos los vehículos que pertenecen a esta marca.
   *
   * @return \Illuminate\Database\Eloquent\Relations\HasMany
   */
  public function vehiculos(): HasMany
  {
    return $this->hasMany(Vehiculo::class, 'marca_id');
  }
}
