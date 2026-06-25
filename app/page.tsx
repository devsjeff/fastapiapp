"use client";
import {useState, useEffect} from "react" ;

export default function Home(){

  let [data , set_data]= useState([]) ;
  useEffect(() => {
    async function load() {
      const response = await fetch("http://localhost:8000/");
      const messages = await response.json();
      set_data(messages);
    }

    load();
  }, []);

  return (
    <>
      {data.map((item) => (
        <h1 key={item.id} >
          {item.Message}
        </h1>
      ))}
    </>
  );

}