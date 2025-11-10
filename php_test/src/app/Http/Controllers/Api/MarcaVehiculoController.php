<?php

namespace App\Http\Controllers\Api;

use App\Http\Controllers\Controller;
use App\Http\Requests\StoreMarcaVehiculoRequest;
use App\Http\Requests\UpdateMarcaVehiculoRequest;
use App\Http\Resources\MarcaVehiculoResource;
use App\Models\MarcaVehiculo;
use Illuminate\Http\JsonResponse;
use Illuminate\Http\Resources\Json\AnonymousResourceCollection;

/**
 * Controlador de API para Marcas de Vehículos
 * 
 * Gestiona las operaciones CRUD para las marcas de vehículos a través de la API REST.
 * 
 * @package App\Http\Controllers\Api
 * @author ICANH
 * @version 1.0.0
 */
class MarcaVehiculoController extends Controller
{
  /**
   * @OA\Get(
   *     path="/api/marcas",
   *     operationId="getMarcas",
   *     tags={"Marcas"},
   *     summary="Listar todas las marcas",
   *     @OA\Response(response="200", description="Lista de marcas exitosa")
   * )
   */
  public function index(): AnonymousResourceCollection
  {
    $marcas = MarcaVehiculo::with('vehiculos')->get();
    return MarcaVehiculoResource::collection($marcas);
  }

  /**
   * Crear nueva marca de vehículo
   * 
   * @OA\Post(
   *     path="/api/marcas",
   *     summary="Crear una nueva marca",
   *     tags={"Marcas"},
   *     @OA\RequestBody(
   *         required=true,
   *         @OA\JsonContent(
   *             required={"nombre_marca", "pais"},
   *             @OA\Property(property="nombre_marca", type="string", example="Honda"),
   *             @OA\Property(property="pais", type="string", example="Japón")
   *         )
   *     ),
   *     @OA\Response(
   *         response=201,
   *         description="Marca creada exitosamente",
   *         @OA\JsonContent(
   *             @OA\Property(
   *                 property="data",
   *                 type="object",
   *                 @OA\Property(property="id", type="integer", example=1),
   *                 @OA\Property(property="nombre_marca", type="string", example="Honda"),
   *                 @OA\Property(property="pais", type="string", example="Japón")
   *             )
   *         )
   *     ),
   *     @OA\Response(
   *         response=422,
   *         description="Error de validación"
   *     )
   * )
   */
  public function store(StoreMarcaVehiculoRequest $request): JsonResponse
  {
    $marca = MarcaVehiculo::create($request->validated());

    return (new MarcaVehiculoResource($marca))
      ->response()
      ->setStatusCode(201);
  }

  /**
   * Mostrar una marca de vehículo específica
   * 
   * @OA\Get(
   *     path="/api/marcas/{id}",
   *     summary="Obtener una marca específica",
   *     tags={"Marcas"},
   *     @OA\Parameter(
   *         name="id",
   *         in="path",
   *         required=true,
   *         description="ID de la marca",
   *         @OA\Schema(type="integer")
   *     ),
   *     @OA\Response(
   *         response=200,
   *         description="Marca encontrada",
   *         @OA\JsonContent(
   *             @OA\Property(
   *                 property="data",
   *                 type="object",
   *                 @OA\Property(property="id", type="integer", example=1),
   *                 @OA\Property(property="nombre_marca", type="string", example="Toyota"),
   *                 @OA\Property(property="pais", type="string", example="Japón"),
   *                 @OA\Property(property="vehiculos", type="array", @OA\Items())
   *             )
   *         )
   *     ),
   *     @OA\Response(
   *         response=404,
   *         description="Marca no encontrada"
   *     )
   * )
   */
  public function show(MarcaVehiculo $marcaVehiculo): MarcaVehiculoResource
  {
    $marcaVehiculo->load('vehiculos');
    return new MarcaVehiculoResource($marcaVehiculo);
  }

  /**
   * Actualizar una marca de vehículo existente
   * 
   * @OA\Put(
   *     path="/api/marcas/{id}",
   *     summary="Actualizar una marca",
   *     tags={"Marcas"},
   *     @OA\Parameter(
   *         name="id",
   *         in="path",
   *         required=true,
   *         description="ID de la marca",
   *         @OA\Schema(type="integer")
   *     ),
   *     @OA\RequestBody(
   *         required=true,
   *         @OA\JsonContent(
   *             @OA\Property(property="nombre_marca", type="string", example="Toyota Motor"),
   *             @OA\Property(property="pais", type="string", example="Japón")
   *         )
   *     ),
   *     @OA\Response(
   *         response=200,
   *         description="Marca actualizada exitosamente"
   *     ),
   *     @OA\Response(
   *         response=404,
   *         description="Marca no encontrada"
   *     ),
   *     @OA\Response(
   *         response=422,
   *         description="Error de validación"
   *     )
   * )
   */
  public function update(UpdateMarcaVehiculoRequest $request, MarcaVehiculo $marcaVehiculo): MarcaVehiculoResource
  {
    $marcaVehiculo->update($request->validated());

    return new MarcaVehiculoResource($marcaVehiculo);
  }

  /**
   * Eliminar una marca de vehículo
   * 
   * @OA\Delete(
   *     path="/api/marcas/{id}",
   *     summary="Eliminar una marca",
   *     tags={"Marcas"},
   *     @OA\Parameter(
   *         name="id",
   *         in="path",
   *         required=true,
   *         description="ID de la marca",
   *         @OA\Schema(type="integer")
   *     ),
   *     @OA\Response(
   *         response=204,
   *         description="Marca eliminada exitosamente"
   *     ),
   *     @OA\Response(
   *         response=404,
   *         description="Marca no encontrada"
   *     )
   * )
   */
  public function destroy(MarcaVehiculo $marcaVehiculo): JsonResponse
  {
    $marcaVehiculo->delete();

    return response()->json(null, 204);
  }
}
