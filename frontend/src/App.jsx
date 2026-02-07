
import { useEffect, useState } from "react";
import axios from "axios";

export default function App(){
  const [vehicles,setVehicles]=useState([])

  useEffect(()=>{
    axios.get("/vehicles").then(r=>setVehicles(r.data))
  },[])

  return (
    <div style={{padding:20,fontFamily:"sans-serif"}}>
      <h1>RentPro Vehicles (DB Connected)</h1>
      <p>Add vehicles from /docs API then refresh here.</p>
      <ul>
        {vehicles.map(v=> (
          <li key={v.id}>{v.brand} {v.model} - {v.plate}</li>
        ))}
      </ul>
    </div>
  )
}
