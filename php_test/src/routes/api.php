<?php

use App\Http\Controllers\Api\MarcaVehiculoController;
use App\Http\Controllers\Api\PersonaController;
use App\Http\Controllers\Api\VehiculoController;
use Illuminate\Support\Facades\Route;

Route::apiResource('marcas', MarcaVehiculoController::class)->parameters(['marcas' => 'marcaVehiculo']);

Route::apiResource('personas', PersonaController::class);
Route::get('personas/{persona}/vehiculos', [PersonaController::class, 'vehiculos']);

Route::apiResource('vehiculos', VehiculoController::class);
Route::post('vehiculos/{vehiculo}/propietarios', [VehiculoController::class, 'attachPropietario']);
Route::delete('vehiculos/{vehiculo}/propietarios/{persona}', [VehiculoController::class, 'detachPropietario']);
Route::get('vehiculos/{vehiculo}/propietarios', [VehiculoController::class, 'propietarios']);
