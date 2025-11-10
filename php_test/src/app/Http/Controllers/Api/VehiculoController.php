<?php

namespace App\Http\Controllers\Api;

use App\Http\Controllers\Controller;
use App\Http\Requests\AttachPropietarioRequest;
use App\Http\Requests\StoreVehiculoRequest;
use App\Http\Requests\UpdateVehiculoRequest;
use App\Http\Resources\PersonaResource;
use App\Http\Resources\VehiculoResource;
use App\Models\Vehiculo;
use App\Models\Persona;
use Illuminate\Http\JsonResponse;
use Illuminate\Http\Resources\Json\AnonymousResourceCollection;

class VehiculoController extends Controller
{
  /**
   * Display a listing of the resource.
   * 
   * @OA\Get(
   *     path="/api/vehiculos",
   *     summary="Listar todos los vehículos",
   *     tags={"Vehículos"},
   *     @OA\Response(
   *         response=200,
   *         description="Lista de vehículos exitosa",
   *         @OA\JsonContent(
   *             type="object",
   *             @OA\Property(
   *                 property="data",
   *                 type="array",
   *                 @OA\Items(
   *                     type="object",
   *                     @OA\Property(property="id", type="integer", example=1),
   *                     @OA\Property(property="modelo", type="string", example="Corolla"),
   *                     @OA\Property(property="color", type="string", example="Rojo"),
   *                     @OA\Property(property="numero_puertas", type="integer", example=4),
   *                     @OA\Property(property="marca", type="object")
   *                 )
   *             )
   *         )
   *     )
   * )
   */
  public function index(): AnonymousResourceCollection
  {
    $vehiculos = Vehiculo::with(['marca', 'propietarios'])->get();
    return VehiculoResource::collection($vehiculos);
  }

  /**
   * Store a newly created resource in storage.
   * 
   * @OA\Post(
   *     path="/api/vehiculos",
   *     summary="Crear un nuevo vehículo",
   *     tags={"Vehículos"},
   *     @OA\RequestBody(
   *         required=true,
   *         @OA\JsonContent(
   *             required={"marca_id", "modelo", "color", "numero_puertas"},
   *             @OA\Property(property="marca_id", type="integer", example=1),
   *             @OA\Property(property="modelo", type="string", example="Camry"),
   *             @OA\Property(property="color", type="string", example="Azul"),
   *             @OA\Property(property="numero_puertas", type="integer", example=4)
   *         )
   *     ),
   *     @OA\Response(
   *         response=201,
   *         description="Vehículo creado exitosamente"
   *     ),
   *     @OA\Response(
   *         response=422,
   *         description="Error de validación"
   *     )
   * )
   */
  public function store(StoreVehiculoRequest $request): JsonResponse
  {
    $vehiculo = Vehiculo::create($request->validated());
    $vehiculo->load('marca');

    return (new VehiculoResource($vehiculo))
      ->response()
      ->setStatusCode(201);
  }

  /**
   * Display the specified resource.
   * 
   * @OA\Get(
   *     path="/api/vehiculos/{id}",
   *     summary="Obtener un vehículo específico",
   *     tags={"Vehículos"},
   *     @OA\Parameter(
   *         name="id",
   *         in="path",
   *         required=true,
   *         description="ID del vehículo",
   *         @OA\Schema(type="integer")
   *     ),
   *     @OA\Response(
   *         response=200,
   *         description="Vehículo encontrado"
   *     ),
   *     @OA\Response(
   *         response=404,
   *         description="Vehículo no encontrado"
   *     )
   * )
   */
  public function show(Vehiculo $vehiculo): VehiculoResource
  {
    $vehiculo->load(['marca', 'propietarios']);
    return new VehiculoResource($vehiculo);
  }

  /**
   * Update the specified resource in storage.
   * 
   * @OA\Put(
   *     path="/api/vehiculos/{id}",
   *     summary="Actualizar un vehículo",
   *     tags={"Vehículos"},
   *     @OA\Parameter(
   *         name="id",
   *         in="path",
   *         required=true,
   *         description="ID del vehículo",
   *         @OA\Schema(type="integer")
   *     ),
   *     @OA\RequestBody(
   *         required=true,
   *         @OA\JsonContent(
   *             @OA\Property(property="marca_id", type="integer", example=1),
   *             @OA\Property(property="modelo", type="string", example="Camry"),
   *             @OA\Property(property="color", type="string", example="Negro"),
   *             @OA\Property(property="numero_puertas", type="integer", example=4)
   *         )
   *     ),
   *     @OA\Response(
   *         response=200,
   *         description="Vehículo actualizado exitosamente"
   *     ),
   *     @OA\Response(
   *         response=404,
   *         description="Vehículo no encontrado"
   *     ),
   *     @OA\Response(
   *         response=422,
   *         description="Error de validación"
   *     )
   * )
   */
  public function update(UpdateVehiculoRequest $request, Vehiculo $vehiculo): VehiculoResource
  {
    $vehiculo->update($request->validated());
    $vehiculo->load('marca');

    return new VehiculoResource($vehiculo);
  }

  /**
   * Remove the specified resource from storage.
   * 
   * @OA\Delete(
   *     path="/api/vehiculos/{id}",
   *     summary="Eliminar un vehículo",
   *     tags={"Vehículos"},
   *     @OA\Parameter(
   *         name="id",
   *         in="path",
   *         required=true,
   *         description="ID del vehículo",
   *         @OA\Schema(type="integer")
   *     ),
   *     @OA\Response(
   *         response=200,
   *         description="Vehículo eliminado exitosamente"
   *     ),
   *     @OA\Response(
   *         response=404,
   *         description="Vehículo no encontrado"
   *     )
   * )
   */
  public function destroy(Vehiculo $vehiculo): JsonResponse
  {
    $vehiculo->delete();

    return response()->json([
      'message' => 'Vehículo eliminado exitosamente'
    ], 200);
  }

  /**
   * Attach an owner to a vehicle.
   * 
   * @OA\Post(
   *     path="/api/vehiculos/{id}/propietarios",
   *     summary="Agregar propietario a un vehículo",
   *     tags={"Vehículos"},
   *     @OA\Parameter(
   *         name="id",
   *         in="path",
   *         required=true,
   *         description="ID del vehículo",
   *         @OA\Schema(type="integer")
   *     ),
   *     @OA\RequestBody(
   *         required=true,
   *         @OA\JsonContent(
   *             required={"persona_id"},
   *             @OA\Property(property="persona_id", type="integer", example=1)
   *         )
   *     ),
   *     @OA\Response(
   *         response=200,
   *         description="Propietario agregado exitosamente"
   *     ),
   *     @OA\Response(
   *         response=400,
   *         description="La persona ya es propietaria"
   *     ),
   *     @OA\Response(
   *         response=404,
   *         description="Vehículo o persona no encontrado"
   *     )
   * )
   */
  public function attachPropietario(AttachPropietarioRequest $request, Vehiculo $vehiculo): JsonResponse
  {
    $personaId = $request->validated()['persona_id'];

    // Verificar si ya existe la relación
    if ($vehiculo->propietarios()->where('persona_id', $personaId)->exists()) {
      return response()->json([
        'message' => 'Esta persona ya es propietaria de este vehículo'
      ], 400);
    }

    $vehiculo->propietarios()->attach($personaId);
    $vehiculo->load('propietarios');

    return response()->json([
      'message' => 'Propietario agregado exitosamente',
      'vehiculo' => new VehiculoResource($vehiculo)
    ], 200);
  }

  /**
   * Detach an owner from a vehicle.
   * 
   * @OA\Delete(
   *     path="/api/vehiculos/{vehiculo}/propietarios/{persona}",
   *     summary="Eliminar propietario de un vehículo",
   *     tags={"Vehículos"},
   *     @OA\Parameter(
   *         name="vehiculo",
   *         in="path",
   *         required=true,
   *         description="ID del vehículo",
   *         @OA\Schema(type="integer")
   *     ),
   *     @OA\Parameter(
   *         name="persona",
   *         in="path",
   *         required=true,
   *         description="ID de la persona",
   *         @OA\Schema(type="integer")
   *     ),
   *     @OA\Response(
   *         response=200,
   *         description="Propietario eliminado exitosamente"
   *     ),
   *     @OA\Response(
   *         response=422,
   *         description="La persona no es propietaria"
   *     ),
   *     @OA\Response(
   *         response=404,
   *         description="Vehículo o persona no encontrado"
   *     )
   * )
   */
  public function detachPropietario(Vehiculo $vehiculo, Persona $persona): JsonResponse
  {
    if (!$vehiculo->propietarios()->where('persona_id', $persona->id)->exists()) {
      return response()->json([
        'message' => 'Esta persona no es propietaria de este vehículo'
      ], 422);
    }

    $vehiculo->propietarios()->detach($persona->id);

    return response()->json([
      'message' => 'Propietario eliminado exitosamente'
    ], 200);
  }

  /**
   * Get all owners of a vehicle.
   * 
   * @OA\Get(
   *     path="/api/vehiculos/{id}/propietarios",
   *     summary="Obtener propietarios de un vehículo",
   *     tags={"Vehículos"},
   *     @OA\Parameter(
   *         name="id",
   *         in="path",
   *         required=true,
   *         description="ID del vehículo",
   *         @OA\Schema(type="integer")
   *     ),
   *     @OA\Response(
   *         response=200,
   *         description="Lista de propietarios"
   *     ),
   *     @OA\Response(
   *         response=404,
   *         description="Vehículo no encontrado"
   *     )
   * )
   */
  public function propietarios(Vehiculo $vehiculo): AnonymousResourceCollection
  {
    return PersonaResource::collection($vehiculo->propietarios);
  }
}
